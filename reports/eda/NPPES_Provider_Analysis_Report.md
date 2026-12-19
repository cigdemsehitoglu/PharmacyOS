# NPPES Provider Portfolio Analysis

**Project:** PharmacyOS – Pharmaceutical Data Intelligence and Analytics Platform

**Dataset:** NPPES Providers and Provider Taxonomy Associations

**Analysis Type:** Exploratory Data Analysis and Data Quality Assessment


## 1. Executive Summary


The NPPES provider analysis examined 112,753 provider-level
records and 187,237 provider-taxonomy association records.

The provider dataset contains 112,753 unique NPIs, with no
duplicate provider identifiers identified in the structural
and identifier validation checks.

All records in the current extract are classified as
Organization Provider. Therefore, comparisons between
individual and organization providers are not supported
by the available data.

The taxonomy analysis identified 12 distinct taxonomy codes.
A substantial proportion of providers have multiple taxonomy
associations, demonstrating the importance of separating
provider-level records from association-level records.

A total of 2,705 providers have no primary taxonomy
association. These records should be treated as review items
rather than automatically classified as invalid.

Structural, identifier, and taxonomy-format checks did not
identify issues in the tested fields. The postal code review
also confirmed that the apparent US ZIP exceptions were
nine-digit ZIP+4 values stored without a hyphen. All 112,735
populated US postal codes passed the revised format validation.

Important limitations remain. Individual name and credential
fields are empty, provider status dates have very low coverage,
and the available extract does not support comprehensive
licensure or operational-status verification.

No validated relationship between NPPES provider records
and FDA product records has been established. Consequently,
the analysis does not infer product ownership, manufacturing,
distribution, or dispensing relationships.

Overall, the dataset provides a structurally consistent
provider and taxonomy portfolio for descriptive analysis,
subject to the documented coverage, attribute, and
relationship limitations.


## 2. Provider Portfolio Metrics

| metric | value |
| --- | --- |
| Provider records | 112753 |
| Unique provider NPIs | 112753 |
| Taxonomy association records | 187237 |
| Distinct taxonomy codes | 12 |
| Providers with multiple taxonomy associations | 60856 |
| Providers without a primary taxonomy | 2705 |
| Documented data limitations | 11 |
| High-impact data limitations | 5 |

## 3. Key Observations

| observation_area | observation | analytical_implication |
| --- | --- | --- |
| Provider Portfolio Size | The dataset contains 112,753 provider records and 112,753 unique NPIs. | The provider-level dataset contains one record per unique NPI. |
| Entity Type | All 112,753 records are classified as Organization Provider. | The current dataset does not support a comparison between individual and organization providers. |
| Geographic Distribution | California (CA) is the largest represented state or region, with 9,955 provider records. | Provider records are geographically concentrated in selected regions. |
| Taxonomy Distribution | Taxonomy code 3336C0003X accounts for 89,661 associations (47.89%). | The taxonomy portfolio is concentrated in a limited number of taxonomy classifications. |
| Primary Taxonomy | 2,705 providers (2.40%) have no primary taxonomy association. | These records should be reviewed separately; the absence of a primary indicator is not automatically evidence of an invalid provider. |
| Multiple Taxonomy Associations | 60,856 providers have more than one taxonomy association. | Provider-level and taxonomy-association-level records must be analyzed separately. |
| Name Attribute Completeness | First name, last name, middle name, and credential fields contain no populated values. | Individual-level name and credential analysis cannot be performed using the current extract. |
| Provider Status Dates | Deactivation and reactivation dates each have 0.15% completeness. | Provider status history cannot be comprehensively evaluated from these date fields. |
| Address Completeness | Address line 2 has 9.44% completeness. | Secondary address details are sparsely populated; this does not necessarily indicate an invalid address. |
| Postal Code Quality | All 112,735 populated US postal codes passed format validation after ZIP+4 normalization. | The apparent postal code exceptions were caused by nine-digit ZIP+4 values stored without a hyphen. |

## 4. Data Quality Assessment

| issue_category | issue | issue_count | severity |
| --- | --- | --- | --- |
| Structural Integrity | Empty provider dataset | 0 | No issue |
| Structural Integrity | Empty taxonomy dataset | 0 | No issue |
| Structural Integrity | Duplicate provider rows | 0 | No issue |
| Structural Integrity | Duplicate taxonomy rows | 0 | No issue |
| Structural Integrity | Null provider IDs | 0 | No issue |
| Structural Integrity | Duplicate provider IDs | 0 | No issue |
| Structural Integrity | Null taxonomy IDs | 0 | No issue |
| Structural Integrity | Duplicate taxonomy IDs | 0 | No issue |
| Identifier Integrity | Duplicate provider NPI records | 0 | No issue |
| Identifier Integrity | Invalid taxonomy NPI formats | 0 | No issue |
| Taxonomy Integrity | Invalid taxonomy code lengths | 0 | No issue |
| Attribute Consistency | Invalid entity type values | 0 | No issue |
| Attribute Consistency | Provider name-field consistency exceptions | 0 | No issue |
| Attribute Consistency | Postal codes outside US ZIP format | 0 | No issue |
| Attribute Consistency | Invalid populated telephone values | 0 | No issue |
| Attribute Consistency | Unparsed populated source date values | 0 | No issue |
| Postal Code Normalization | US postal codes normalized successfully | 112735 | Validated |
| Postal Code Normalization | Remaining US postal code format exceptions | 0 | No issue |

## 5. Data Limitations

| limitation_area | limitation | analytical_impact | impact_level |
| --- | --- | --- | --- |
| Cross-Dataset Relationships | No validated provider-to-FDA-product relationship has been established. | Provider records should not be interpreted as manufacturers, distributors, or owners of specific drug products without additional evidence. | High |
| Dataset Coverage | The analysis covers only the 112,753 provider records available in the current database extract. | Results should not be interpreted as a complete representation of all NPI records. | High |
| Entity Type Representation | All records in the current extract are classified as Organization Provider. | Comparisons between individual and organization providers are not supported by this extract. | High |
| Licensure and Operational Status | An NPI record or taxonomy association does not by itself establish current professional licensure or active pharmacy operations. | The dataset cannot independently verify current licensure or operating status. | High |
| Provider Names | First name, last name, middle name, and credential fields contain no populated values. | Individual name and credential analyses cannot be conducted. | High |
| Database Timestamps | created_at and updated_at represent database-level timestamps rather than verified NPPES source dates. | These fields should not be used as substitutes for original provider registration dates. | Medium |
| Geographic Classification | The state field contains standard state codes, territory and military codes, and non-standard values. | Geographic comparisons depend on normalization and classification rules. | Medium |
| Postal Code Validation | Postal code validation checks format, not whether a postal code corresponds to a real or deliverable address. | Passing format validation does not establish address accuracy. | Medium |
| Primary Taxonomy | 2,705 providers have no primary taxonomy association. | Primary taxonomy comparisons require caution for providers without a primary designation. | Medium |
| Provider Date History | Enumeration date is not available as a source column; deactivation and reactivation dates have very low coverage. | Provider registration history and status transitions cannot be comprehensively reconstructed. | Medium |
| Taxonomy Coverage | The current taxonomy dataset contains 12 distinct taxonomy codes. | Findings describe the taxonomy codes present in this extract and should not be generalized to all taxonomy classifications. | Medium |

## 6. Limitation Impact Summary

| impact_level | limitation_count | limitation_areas | percentage |
| --- | --- | --- | --- |
| High | 5 | Cross-Dataset Relationships; Dataset Coverage; Entity Type Representation; Licensure and Operational Status; Provider Names | 45.45 |
| Medium | 6 | Database Timestamps; Geographic Classification; Postal Code Validation; Primary Taxonomy; Provider Date History; Taxonomy Coverage | 54.55 |
| Low | 0 |  | 0.0 |

## 7. Analytical Conclusion

| dimension | result | conclusion |
| --- | --- | --- |
| Portfolio Size | 112,753 provider records | One unique provider record per NPI. |
| Taxonomy Portfolio | 187,237 associations; 12 distinct codes | Multiple taxonomy associations are common. |
| Primary Taxonomy | 2,705 providers without primary designation | These records require contextual review. |
| Structural Integrity | No tested structural or identifier issues | The tested database structure is consistent. |
| Postal Code Quality | 112,735 US postal codes passed format validation | ZIP+4 values were normalized successfully. |
| Attribute Completeness | Name and credential fields are empty | Person-level profiling is limited. |
| Operational Verification | Licensure and pharmacy activity not independently verified | NPI data alone cannot establish operational status. |
| Cross-Dataset Linkage | No validated provider-to-product relationship | No unsupported FDA product linkage is inferred. |

## 8. Figure Inventory

| figure | filename | file_exists | file_size_bytes | image_readable | image_format | image_width | image_height |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Figure 1 | 01_provider_entity_type_distribution.png | True | 73864 | True | PNG | 2963 | 1770 |
| Figure 2 | 02_top_provider_states_and_regions.png | True | 149008 | True | PNG | 3563 | 2370 |
| Figure 3 | 03_provider_country_distribution.png | True | 85359 | True | PNG | 2951 | 2070 |
| Figure 4 | 04_taxonomy_association_distribution.png | True | 165569 | True | PNG | 3544 | 2370 |
| Figure 5 | 05_primary_secondary_taxonomy_distribution.png | True | 86006 | True | PNG | 2663 | 1770 |
| Figure 6 | 06_taxonomy_associations_per_provider.png | True | 96871 | True | PNG | 3264 | 1770 |
| Figure 7 | 07_primary_taxonomy_coverage.png | True | 83504 | True | PNG | 2663 | 1770 |
| Figure 8 | 08_geographic_data_completeness.png | True | 107516 | True | PNG | 3256 | 2070 |
| Figure 9 | 09_provider_taxonomy_relationship_categories.png | True | 119580 | True | PNG | 3260 | 2070 |
| Figure 10 | 10_provider_attribute_completeness.png | True | 207044 | True | PNG | 3565 | 2670 |