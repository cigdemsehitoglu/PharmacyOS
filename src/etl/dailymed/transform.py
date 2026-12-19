
# Transform DailyMed SPL XML data

from io import BytesIO
from zipfile import ZipFile, BadZipFile
from xml.etree import ElementTree as ET
from typing import Iterable
import logging

logger = logging.getLogger("dailymed_transformer")

# FDA National Drug Code code system OID
NDC_CODE_SYSTEM = "2.16.840.1.113883.6.69"


def local_name(tag: str) -> str:
    """Remove XML namespace from tag."""
    return tag.split("}")[-1]


def direct_child(element, tag_name: str):
    """Find a direct child by local XML tag name."""
    for child in element:
        if local_name(child.tag) == tag_name:
            return child
    return None


def element_text(element) -> str | None:
    """Return normalized text from an XML element."""
    if element is None:
        return None

    value = "".join(element.itertext()).strip()
    return value or None


def descendant_text(element, tag_name: str) -> str | None:
    """Find the first descendant with the requested tag."""
    for child in element.iter():
        if local_name(child.tag) == tag_name:
            value = element_text(child)
            if value:
                return value
    return None


def extract_ndcs(root) -> list[str]:
    """Extract FDA NDC codes using the official code system."""
    ndcs = set()

    for element in root.iter():
        if local_name(element.tag) != "code":
            continue

        if element.attrib.get("codeSystem") == NDC_CODE_SYSTEM:
            value = element.attrib.get("code")

            if value:
                ndcs.add(value.strip())

    return sorted(ndcs)


def extract_ingredients(root) -> list[dict]:
    """Extract active ingredients (ACTIM), excluding inactive ingredients."""
    ingredients = []

    for element in root.iter():
        if local_name(element.tag) != "ingredient":
            continue

        if element.attrib.get("classCode") != "ACTIM":
            continue

        substance = None

        for child in element.iter():
            if local_name(child.tag) == "ingredientSubstance":
                substance = child
                break

        if substance is None:
            continue

        name = descendant_text(substance, "name")

        if not name:
            continue

        quantity = None

        for child in element.iter():
            if local_name(child.tag) == "quantity":
                quantity = child
                break

        strength = None

        if quantity is not None:
            numerator = None
            denominator = None

            for child in quantity:
                tag = local_name(child.tag)

                if tag == "numerator":
                    numerator = child
                elif tag == "denominator":
                    denominator = child

            if numerator is not None:
                value = numerator.attrib.get("value")
                unit = numerator.attrib.get("unit")

                if value:
                    strength = f"{value} {unit or ''}".strip()

            if denominator is not None and strength:
                den_value = denominator.attrib.get("value")
                den_unit = denominator.attrib.get("unit")

                if den_value and den_value != "1":
                    strength += f" / {den_value} {den_unit or ''}".strip()

        ingredients.append({
            "ingredient_name": name,
            "strength": strength,
        })

    # Remove exact duplicates
    unique = {
        (item["ingredient_name"], item["strength"]): item
        for item in ingredients
    }

    return list(unique.values())


def transform_spl_xml(
    xml_content: bytes,
    category: str,
    filename: str,
) -> dict:
    """Transform one DailyMed SPL XML document."""

    root = ET.fromstring(xml_content)

    # SPL Set ID is stored in the root attribute of setId.
    set_id_element = direct_child(root, "setId")
    set_id = (
        set_id_element.attrib.get("root")
        if set_id_element is not None
        else None
    )

    # Document ID is different from SPL Set ID.
    document_id_element = direct_child(root, "id")
    document_id = (
        document_id_element.attrib.get("root")
        if document_id_element is not None
        else None
    )

    title = element_text(direct_child(root, "title"))

    # Publication/effective date is an XML attribute.
    effective_time = direct_child(root, "effectiveTime")
    published_date = (
        effective_time.attrib.get("value")
        if effective_time is not None
        else None
    )

    # Manufacturer / organization name
    manufacturer = None

    for element in root.iter():
        if local_name(element.tag) == "representedOrganization":
            manufacturer = descendant_text(element, "name")
            if manufacturer:
                break

    if not set_id:
        raise ValueError("SPL Set ID root attribute not found")

    ingredients = extract_ingredients(root)
    ndcs = extract_ndcs(root)

    return {
        "set_id": set_id,
        "document_id": document_id,
        "title": title,
        "published_date": published_date,
        "manufacturer": manufacturer,
        "category": category,
        "source_filename": filename,
        "ndcs": ndcs,
        "ingredients": ingredients,
    }


def transform_dailymed_files(
    extracted_files: Iterable[dict],
) -> dict:
    """Transform nested DailyMed ZIP files into structured records."""

    labels = []
    ingredients = []
    ndc_crosswalk = []
    rejected = []

    for file_record in extracted_files:
        category = file_record["category"]
        filename = file_record["filename"]
        content = file_record["content"]

        try:
            with ZipFile(BytesIO(content), "r") as inner_zip:

                xml_files = [
                    name
                    for name in inner_zip.namelist()
                    if name.lower().endswith(".xml")
                ]

                if not xml_files:
                    rejected.append({
                        "filename": filename,
                        "xml_filename": None,
                        "error": "No XML file found in inner ZIP",
                    })
                    continue

                for xml_name in xml_files:
                    try:
                        xml_content = inner_zip.read(xml_name)

                        record = transform_spl_xml(
                            xml_content,
                            category,
                            filename,
                        )

                        labels.append({
                            key: value
                            for key, value in record.items()
                            if key not in {"ndcs", "ingredients"}
                        })

                        for ingredient in record["ingredients"]:
                            ingredients.append({
                                "set_id": record["set_id"],
                                **ingredient,
                            })

                        for ndc in record["ndcs"]:
                            ndc_crosswalk.append({
                                "set_id": record["set_id"],
                                "ndc": ndc,
                            })

                    except Exception as exc:
                        rejected.append({
                            "filename": filename,
                            "xml_filename": xml_name,
                            "error": str(exc),
                        })

        except (BadZipFile, KeyError) as exc:
            rejected.append({
                "filename": filename,
                "xml_filename": None,
                "error": str(exc),
            })

    logger.info(
        "DailyMed transform completed | labels=%s | ingredients=%s | NDCs=%s | rejected=%s",
        len(labels),
        len(ingredients),
        len(ndc_crosswalk),
        len(rejected),
    )

    return {
        "labels": labels,
        "ingredients": ingredients,
        "ndc_crosswalk": ndc_crosswalk,
        "rejected": rejected,
    }
