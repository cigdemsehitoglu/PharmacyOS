# PharmacyOS — Final Data Quality Assessment

**Assessment date:** 15 December 2026
**Project:** PharmacyOS
**Assessment scope:** Structural quality, source reconciliation and cross-dataset validation

## 1. Executive Summary

The consolidated master finding register contains:

- **7 PASS**
- **8 REVIEW**
- **0 FAIL**

NPPES data quality is now **PASS**. The 402 primary taxonomy flag inconsistencies were corrected through an ETL transformation fix and controlled NPPES reload.

The 2,303 remaining records without a primary taxonomy inside the pharmacy-only taxonomy subset were verified against all 15 source taxonomy slots. Each has exactly one primary `Y`, but that primary taxonomy is outside the pharmacy taxonomy list. This is expected behavior for the pharmacy-filtered dataset.

Cross-Dataset reconciliation is now **9 PASS / 3 REVIEW / 0 FAIL**. These aggregate checks overlap with source-specific findings and are not counted again in the master finding totals.

## 2. Structural Quality Scores

| dimension | score | tested | exceptions | scope |
| --- | --- | --- | --- | --- |
| Completeness | 99.9984% | 2158192 | 35 | Critical fields in seven populated source tables |
| Uniqueness | 100.0000% | 912912 | 0 | Seven populated primary-key checks |
| Validity | 100.0000% | 112753 | 0 | NPI format and checksum only |
| Consistency | 100.0000% | 663797 | 0 | Populated declared foreign-key relationships only |

Completeness has 35 missing values across 2,158,192 critical-field observations. The exact score is below 100%, although it rounds to 100.0% at one decimal place.

Validity is scoped to NPI format and checksum. Consistency is scoped to populated declared foreign-key relationships.

## 3. Completeness Exceptions

| table | column | total_rows | missing_rows | completeness_percent |
| --- | --- | --- | --- | --- |
| drug_ingredients | strength | 218460 | 16 | 99.99 |
| dailymed_labels | title | 303 | 19 | 93.73 |

The 19 missing DailyMed title values are recorded in the source audit evidence. Their source-level origin has not yet been fully established.

## 4. Foreign-Key Applicability

| child_table | parent_table | checked_rows | orphan_rows | revised_status |
| --- | --- | --- | --- | --- |
| dailymed_label_products | products | 426 | 0 | PASS |
| dailymed_label_products | dailymed_labels | 426 | 0 | PASS |
| drug_ingredients | products | 218460 | 0 | PASS |
| inventory_movements | stock_lots | 0 | 0 | N/A |
| inventory_movements | products | 0 | 0 | N/A |
| inventory_movements | sales | 0 | 0 | N/A |
| nppes_provider_taxonomies | nppes_providers | 187237 | 0 | PASS |
| product_packages | products | 257248 | 0 | PASS |
| sale_items | stock_lots | 0 | 0 | N/A |
| sale_items | products | 0 | 0 | N/A |
| sale_items | sales | 0 | 0 | N/A |
| stock_lots | products | 0 | 0 | N/A |
| stock_lots | suppliers | 0 | 0 | N/A |

Five relationships had populated rows and were tested. Eight zero-row relationships were classified N/A rather than PASS.

## 5. Soda Quality Contract Verification

- Contracts verified: 7/7.
- Contract execution failures: 0.
- Configured contract checks: 50/50 passed.

Soda results apply to the configured contracts and do not establish complete clinical, regulatory or business-rule correctness.

## 6. Master Findings

| finding_id | area | finding | status | evidence | action |
| --- | --- | --- | --- | --- | --- |
| FDA-001 | FDA | Final batch-first product reconciliation | PASS | 136,485/136,485 database products matched the final batch-first source policy; unexplained=0; missing=0; field differences=0 under this comparison. | Retain the reconciliation evidence and document the selection policy. Do not rerun ETL. |
| FDA-002 | FDA | Package reconciliation | PASS | 257,248/257,248 package matches. | Retain package reconciliation evidence. |
| FDA-003 | FDA | Database-only ingredient keys | REVIEW | 158 database-only ingredient keys were not found in available raw FDA source occurrences. | Historical/source provenance or snapshot coverage remains unresolved; no basis for deletion or an ETL-defect conclusion. | Retain records; do not delete; keep REVIEW as a source/provenance limitation. |
| FDA-004 | FDA | Previously reported 14-field product mismatch | PASS | Final batch-first reconciliation matched 136,485/136,485 products; unexplained=0; missing=0; field differences=0. | Final database is consistent with documented batch-first selection; earlier comparison used different source-variant and cross-NDC matching rules. | Retain both evidence sets and document batch precedence; no ETL rerun required. |
| FDA-005 | FDA | Duplicate and conflicting source NDC variants | PASS | 138,921 source records; 136,485 unique NDCs; 2,436 excess occurrences; 1,902 duplicate NDC groups; 1,818 repeated across batches; 1,902 conflicting source signatures. Final batch-first database match=136,485/136,485. | Source variants are resolved by the documented batch-first policy; no unexplained database products. | Retain duplicate and batch precedence evidence; do not blindly deduplicate or reload. |
| DM-001 | DailyMed | Source archive label identity | PASS | 303/303 labels identified in the source archive; duplicate set_id=0; duplicate document_id=0. | Retain source archive reconciliation evidence. |
| DM-002 | DailyMed | Label-product relationship integrity | PASS | 426/426 links reference existing labels and FDA products; 426/426 NDC comparisons match; no missing relationships. | Retain relationship integrity results. |
| DM-003 | DailyMed | Labels without product links | REVIEW | 6/6 source XMLs validated; 14 NDC occurrences are absent from the current FDA product/package snapshot. | Source-snapshot coverage limitation; no safe product association established; no demonstrated ETL defect. | Retain REVIEW; do not create synthetic product links. |
| DM-004 | DailyMed | Labels with multiple product links | PASS | 70/70 source XMLs validated; 199 relationships; product-set differences=0; invalid relationship rows=0. | Source-confirmed one-to-many relationships; no ETL defect. | Retain source evidence and preserve all valid relationships. |
| DM-005 | DailyMed | NDCs associated with multiple labels | PASS | 2 NDCs; 4/4 source XML records confirm the relationships; zero parse errors. | Source-confirmed multi-label relationships; no ETL defect. | Preserve relationships; do not auto-deduplicate. |
| DM-006 | DailyMed | Missing label titles | REVIEW | 19/19 source XMLs validated; 15 have no direct title element and 4 have an empty title element; all 19 database titles are NULL. | Source title limitation, not a demonstrated extraction defect. | Retain REVIEW; do not synthesize titles; retain source validation evidence. |
| DM-007 | DailyMed | Historical package/product NDC comparison | PASS | 426/426 relationship rows are exact matches across 424 distinct NDCs; zero mismatches. Historical 229+68=297 represents the linked-label population. | Historical label-level comparison was not a valid mismatch test. | Close historical 68 issue and retain the four DM-007 evidence CSVs. |
| NP-001 | NPPES | Provider NPI and primary-key integrity | PASS | 112,753/112,753 provider NPIs valid and unique; 112,753/112,753 provider IDs unique. | Retain NPI and primary-key validation evidence. |
| NP-002 | NPPES | Taxonomy relationship integrity | PASS | 187,237 taxonomy records; invalid NPI=0; duplicate taxonomy pairs=0; orphan taxonomy records=0; providers without taxonomy=0; provider taxonomy code mismatches=0; invalid taxonomy codes=0. | Retain taxonomy integrity evidence. |
| NP-003 | NPPES | Primary taxonomy flag consistency | PASS | The 402 provider/taxonomy flag mismatches were resolved by deduplicating repeated pharmacy taxonomy slots and preserving TRUE when any occurrence has a Y switch. Post-reload mismatches=0. The remaining 2,303 NPIs each have exactly one Y across all 15 source taxonomy slots, and that primary code is outside the pharmacy taxonomy subset. | Retain the deduplication and OR aggregation logic. Preserve the 15-slot source validation evidence. No further NPPES flag correction required. |

## 7. NPPES Primary Taxonomy Resolution

### 402 repaired records

The original NPPES source file repeated the same pharmacy taxonomy code in multiple taxonomy slots. For affected NPI records, the same code had conflicting `Y` and `N` switches.

The earlier transform selected the first `Y` for the provider record, while the taxonomy UPSERT could overwrite that same code with a later `N`.

The transformation now deduplicates by `(NPI, taxonomy_code)` and preserves `TRUE` when any occurrence is marked `Y`.

Post-reload validation:

- 402/402 affected provider records aligned.
- Provider-taxonomy flag mismatches: 0.
- Provider records: 112,753.
- Taxonomy records: 187,237.
- Orphan taxonomy records: 0.
- Duplicate NPI-taxonomy keys: 0.

### 2,303 valid non-pharmacy primary records

All 2,303 NPIs were found in the source NPPES archive.

For every record:
- Exactly one `Y` exists across all 15 taxonomy slots.
- The primary code is outside the configured pharmacy taxonomy list.
- The selected pharmacy taxonomy slots do not contain a `Y`.
- The corresponding database pharmacy taxonomy records correctly remain non-primary.

These records are therefore classified as valid non-pharmacy primary cases, not unresolved data-quality failures.

Source validation evidence:
`nppes_primary_taxonomy_source_validation_20261215.csv`

Resolution summary:
`nppes_primary_taxonomy_resolution_summary_20261215.csv`

## 8. Phase Status

| phase | status | result |
| --- | --- | --- |
| FDA Data Quality | REVIEW | 2 PASS / 3 REVIEW. Final batch-first reconciliation matched 136,485/136,485 products; 158 database-only ingredient keys and source-variant questions remain open. |
| DailyMed Reconciliation | REVIEW | Detailed reconciliation: 5 PASS / 3 REVIEW / 0 FAIL. 303 labels and 426 links; 19 labels have missing titles. Title completeness is reported separately from relationship checks. |
| NPPES Data Quality | PASS | 13/13 NPPES controls PASS. The 402 primary flag mismatches were resolved. The remaining 2,303 zero-primary pharmacy subset cases were source-verified: each has exactly one primary Y outside the pharmacy taxonomy list. No orphan taxonomy rows or duplicate keys. |
| Cross-Dataset Reconciliation | REVIEW | 9 PASS / 3 REVIEW / 0 FAIL. The NPPES primary taxonomy consistency review is resolved. Three DailyMed-related review items remain. Aggregate counts overlap with source-specific findings. |
| Soda Quality Contracts | PASS | 7/7 contracts passed verification; 50/50 contract checks passed; zero failed checks. |
| Quality Scoring | PASS_WITH_LIMITATIONS | Four structural dimensions recalculated. Eight empty foreign-key relationships are classified N/A, not PASS. Scores apply only to the stated test scopes. |
| Quality Reports & Dashboard | COMPLETE | Updated master findings, NPPES source resolution evidence, CSV reports, Markdown assessments and HTML dashboard generated and read-back verified. |

## 9. Cross-Dataset Reconciliation

| status | count |
| --- | --- |
| PASS | 9 |
| REVIEW | 3 |
| FAIL | 0 |

The NPPES primary taxonomy issue has been resolved. Three DailyMed-related REVIEW items remain in the cross-dataset aggregate.

Cross-dataset counts overlap with source-specific checks and are not added again to the 15-row master findings.

## 10. Remaining REVIEW Items

### FDA
- 158 database-only ingredient keys.
- Earlier 14-field comparison requires reconciliation with the final batch-first policy.
- Conflicting source NDC variants require documented source-version handling.

### DailyMed
- 19 missing title values.
- 6 labels without product links.
- 70 labels with multiple product links.
- 2 NDCs associated with multiple labels.
- 68 unresolved package/product NDC comparisons.

### NPPES
No open NPPES REVIEW findings remain after source-to-target flag reconciliation.

## 11. Limitations

1. FDA source-variant authority has not been independently established.
2. The 158 database-only ingredient keys remain unresolved.
3. DailyMed multiple-link patterns require source semantics and mapping confirmation.
4. NPI format and checksum checks do not establish provider licensure.
5. Structural quality scores do not represent overall clinical or regulatory correctness.
6. Empty transactional foreign-key relationships remain N/A.

## 12. Conclusion

NPPES source-to-target primary taxonomy consistency has been corrected and verified. All 13 NPPES quality controls pass within the stated pharmacy-focused dataset scope.

The master assessment now contains 7 PASS, 8 REVIEW and 0 FAIL findings. Remaining REVIEW items are confined to FDA and DailyMed.

The database was modified only during the controlled NPPES reload. Report generation itself uses the verified results and does not alter database records.
## Final recalculated quality dimensions — 2026-12-15

| Dimension | Score | Tested | Exceptions | Scope |
|---|---:|---:|---:|---|
| Completeness | 99.9984% | 2158192 | 35 | Critical fields in seven populated source tables |
| Uniqueness | 100.0000% | 912912 | 0 | Seven populated primary-key checks |
| Validity | 100.0000% | 112753 | 0 | NPI format and checksum only |
| Consistency | 100.0000% | 663797 | 0 | Populated declared foreign-key relationships only |

**Overall assessment:** PASS_WITH_LIMITATIONS.
No weighted composite score is asserted; the four structural dimensions are reported separately.

Validity covers NPI format and checksum only. Consistency covers populated declared foreign-key relationships only.

 <!-- PHARMACYOS_ADVANCED_DQ_RELEASE_FINAL -->

## Advanced Data Quality release — 2026-12-15

**Analysis status:** COMPLETE_WITH_LIMITATIONS

| Dimension | Score | Tested | Exceptions |
|---|---:|---:|---:|
| Completeness | 99.9984% | 2,158,192 | 35 |
| Uniqueness | 100.0000% | 912,912 | 0 |
| Validity | 100.0000% | 112,753 | 0 |
| Consistency | 100.0000% | 663,797 | 0 |

**Finding disposition:** 12 PASS, 3 REVIEW, 0 FAIL.
**Soda:** 7/7 contract verifications PASS.

The remaining REVIEW items are source/provenance limitations:
FDA-003, DM-003, and DM-006.

**HTML dashboard:** reports/quality/dashboard/index.html
**Excel scorecard:** reports/quality/PharmacyOS_Advanced_Data_Quality_Final.xlsx
**Power BI import package:** reports/powerbi/Advanced_Data_Quality/

Power BI source data, Power Query M files, and DAX measures are prepared.
A native PBIX file still requires Power BI Desktop authoring and validation.
