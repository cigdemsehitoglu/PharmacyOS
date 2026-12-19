# PharmacyOS — Advanced Data Quality Final Disposition

**Date:** 2026-12-15
**Overall status:** PASS_WITH_LIMITATIONS

## Final finding statuses

| Finding | Status |
|---|---|
| FDA-003 | REVIEW |
| FDA-004 | PASS |
| FDA-005 | PASS |
| DM-003 | REVIEW |
| DM-004 | PASS |
| DM-005 | PASS |
| DM-006 | REVIEW |
| DM-007 | PASS |

## FDA reconciliation

### FDA-003 — REVIEW
158 database-only ingredient keys were not found in the available raw FDA source occurrences. No destructive cleanup was performed.
Historical/source provenance or snapshot coverage remains unresolved. This is not sufficient evidence to classify the records as invalid or to attribute them to an ETL defect.
Retain the 158 records. Do not delete them. Keep REVIEW as a documented source/provenance limitation.

### FDA-004 — PASS
Final batch-first reconciliation matched 136,485/136,485 database products; unexplained=0; missing=0; field differences=0. Earlier comparisons used different source-variant and cross-NDC signature matching rules.
The final database is consistent with the documented batch-first source selection policy. The earlier 14-field comparison is superseded and does not demonstrate current row-level ETL mismatches.
Retain both historical and final reconciliation evidence. Document batch precedence. No ETL rerun is required.

### FDA-005 — PASS
138,921 source product records; 136,485 unique NDCs; 2,436 excess duplicate occurrences across 1,902 duplicated NDC groups; 1,818 NDCs repeated across batches; 1,902 conflicting source signatures. Database matches final batch policy for 136,485/136,485 products; unexplained=0.
The raw source contains repeated and conflicting NDC variants. The final batch-first selection policy reproduces the database without unexplained products. This is a documented source variability limitation, not an unresolved ETL discrepancy.
Retain duplicate-group and batch-precedence evidence. Document the deterministic selection policy. Do not blindly deduplicate source records or rerun ETL.

## DailyMed reconciliation

### DM-003 — REVIEW
6/6 source XMLs located and parsed. 14 NDC occurrences across the six labels have no exact FDA product/package match in the December 11, 2026 snapshot.
Source-snapshot coverage limitation. No safe product association is established; no ETL defect is demonstrated.
Retain REVIEW. Do not create synthetic product links. Reassess against a newer authoritative FDA snapshot.

### DM-004 — PASS
70/70 source XMLs and SPL ZIPs validated; 70 multi-product labels and 199 product relationships reviewed. Product-set differences=0; invalid relationship rows=0.
Source-confirmed one-to-many label/product relationships. No ETL defect identified.
Retain source XML validation evidence and preserve all valid relationships.

### DM-005 — PASS
2 NDCs linked to multiple labels. All 4 corresponding source XML records confirm the NDC-label relationships; zero parse errors.
Source-confirmed multi-label relationships. No ETL defect; automatic deduplication is inappropriate.
Retain dm005_source_xml_validation.csv and preserve all confirmed relationships.

### DM-006 — REVIEW
19/19 source XMLs located and parsed. 15 documents have no direct document/title element; 4 have an empty title element. All 19 database titles are NULL.
Title absence originates in source SPL content. Section headings are not valid substitutes for document titles.
Retain REVIEW. Do not synthesize titles. Retain dm006_missing_title_source_validation.csv.

### DM-007 — PASS
426/426 DailyMed relationship rows match FDA product NDCs exactly across 424 distinct NDCs and 297 linked labels. Zero relationship mismatches and zero missing product references. Historical 229+68=297 represents the linked-label population.
The historical label-level comparison was not a definitive package/product mismatch test. Current relationship validation passes.
Close the historical 68-comparison issue. Retain the four DM-007 evidence CSVs.

## Remaining limitations

- FDA-003: 158 database-only ingredient keys still require historical/source provenance; records are retained.
- DM-003: six labels have no product links because their NDC occurrences are absent from the checked FDA snapshot.
- DM-006: 19 source labels lack a usable direct document title.

These are retained as REVIEW limitations. They are not converted to PASS without evidence.

## Completion notes

- PASS findings in this disposition: 5.
- REVIEW findings in this disposition: 3.
- FDA final batch-first product reconciliation: 136,485/136,485.
- FDA source duplicate NDC variants: documented and reconciled under final batch-first precedence.
- DailyMed relationship validation: 426/426 exact NDC matches.
- Historical DailyMed 68 comparison: resolved; not a verified mismatch count.
- No database writes or ETL execution were performed during this register update.
