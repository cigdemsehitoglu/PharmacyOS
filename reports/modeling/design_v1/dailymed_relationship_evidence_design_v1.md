# FDA-DailyMed Relationship Evidence Design

**Project:** PharmacyOS
**Version:** 1.0
**Status:** Logical design completed; implementation pending

## 1. Existing Relationship Profile

- Relationships inspected: 426
- Exact product NDC matches: 426
- NDC mismatches: 0
- SPL set ID corroborations: 5
- SPL document ID corroborations: 320

## 2. Evidence Classification

- **NDC_EXACT_DOCUMENT_ID_ONLY:** 315 relationships; 229 distinct labels; 315 distinct products.
- **NDC_EXACT_NO_SPL_IDENTIFIER_CORROBORATION:** 106 relationships; 102 distinct labels; 104 distinct products.
- **NDC_EXACT_BOTH_SPL_IDENTIFIERS:** 5 relationships; 5 distinct labels; 5 distinct products.

## 3. Existing ETL Matching Behavior

The inspected DailyMed loader:

1. Reads the source NDC relationship records.
2. Generates candidate NDC representations using its normalization helper.
3. Queries products using exact NDC equality against candidate values.
4. Selects the first matching candidate.
5. Stores the matched product NDC in dailymed_label_products.
6. Uses set_id to identify and connect the DailyMed label.

The loader does not use product.spl_id-to-document_id matching
as its primary matching algorithm.

The independent SPL identifier checks in the database are
post-load corroboration, not alternative ETL matching keys.

## 4. Existing Provenance Limitations

The current dailymed_label_products table preserves:

- set_id
- product_id
- matched NDC value

It does not directly preserve:

- Original raw DailyMed NDC input.
- Complete normalization candidate list.
- Selected candidate position.
- Normalization rule identifier and version.
- Matching algorithm identifier and version.
- Decision-level evidence classification.
- Historical match decisions or superseded decisions.
- Independent review information.

The source filename is available through the related DailyMed label
record, but relationship-level provenance is indirect.

## 5. Proposed Logical Evidence Structure

A future relationship evidence entity should include:

| Attribute | Purpose |
|---|---|
| evidence_id | Evidence record identifier |
| label_product_id | Existing label-product relationship reference |
| source_system | DailyMed or other source |
| source_record_id | Original source record reference |
| source_ndc_raw | Original NDC representation |
| normalized_ndc | Candidate comparison representation |
| matched_product_ndc | Selected product NDC |
| normalization_rule | Normalization rule identifier |
| normalization_version | Rule version |
| match_method | Actual matching method |
| candidate_rank | Selected candidate position |
| evidence_class | Corroboration category |
| match_status | Relationship assessment state |
| source_filename | Source archive reference |
| source_published_date | Source publication date |
| evaluated_at | Evaluation timestamp |
| reviewed_at | Optional human review timestamp |
| review_note | Optional review explanation |

## 6. Proposed Evidence Classes

- NDC_EXACT_DOCUMENT_ID_ONLY
- NDC_EXACT_BOTH_SPL_IDENTIFIERS
- NDC_EXACT_NO_SPL_IDENTIFIER_CORROBORATION
- NDC_EXACT_SET_ID_ONLY
- NDC_CANDIDATE
- NDC_AMBIGUOUS
- NDC_UNMATCHED

Evidence class describes observed evidence.
It is not itself a clinical verification status.

## 7. Proposed Relationship Statuses

- DIRECT_SOURCE_ASSERTION
- CONFIRMED
- CANDIDATE
- AMBIGUOUS
- UNMATCHED
- REJECTED
- SUPERSEDED

An exact NDC match can support a direct source assertion.
It must not automatically be interpreted as independent
clinical verification or therapeutic equivalence.

SPL identifier corroboration increases identifier-level evidence
but does not independently establish clinical equivalence.

## 8. Implementation Rules

1. Preserve raw source NDC values.
2. Preserve every matching candidate and the selected candidate.
3. Store the actual rule and algorithm versions.
4. Separate evidence classification from relationship status.
5. Preserve historical decisions instead of overwriting them.
6. Keep unresolved and ambiguous relationships visible.
7. Do not modify the existing ETL loader during this design phase.

## 9. Supporting Artifact

dailymed_relationship_evidence_profile_v1.csv contains one row
per existing DailyMed label-product relationship and its observed
NDC and SPL identifier evidence.

## 10. Implementation Status

Logical evidence model documented.
No new PostgreSQL table has been created.
No existing source records or ETL code have been modified.
