# PharmacyOS — Advanced Data Quality Closure Report

**Report date:** 2026-12-16
**Overall assessment:** PASS_WITH_LIMITATIONS
**Approval status:** Pending project owner review
**Scope:** FDA, DailyMed, RxNorm, RxClass, Soda Data Contracts

---

## 1. Executive Summary

The Advanced Data Quality workstream has been assessed using the available
FDA, DailyMed, RxNorm, RxClass, and Soda validation evidence.

The assessment supports a PASS_WITH_LIMITATIONS disposition.

Core reconciliation results are successful. Three historical findings remain
classified as REVIEW, and additional evidence limitations remain for the
RxClass API archive and the historical Soda execution record.

No database writes, ETL reruns, schema changes, or migrations were performed
as part of this closure assessment.

This report does not authorize the transition to Pharmaceutical Data Modeling
or Pharmaceutical Intelligence Research.

## 2. Consolidated Validation Results

### 2.1 FDA

| Finding | Result | Status |
|---|---|---|
| FDA-003 | 158 database-only ingredient keys lack resolved historical/source provenance | REVIEW |
| FDA-004 | 136,485 / 136,485 products match final batch-first policy; unexplained=0; missing=0; field differences=0 | PASS |
| FDA-005 | Source duplicate NDC variants documented; final batch-first selection reproduces all 136,485 database products | PASS |

The source contained 138,921 product records, 136,485 unique NDCs,
2,436 excess duplicate occurrences across 1,902 duplicated NDC groups,
1,818 NDCs repeated across batches, and 1,902 conflicting source signatures.

The final batch-first policy reproduces the database without unexplained
products. Historical source variability is documented and is not treated
as an unresolved ETL discrepancy.

The 158 FDA-003 records must be retained. Their provenance remains unresolved;
they must not be deleted or classified as invalid without further evidence.

### 2.2 DailyMed

| Finding | Result | Status |
|---|---|---|
| DM-003 | Six source XMLs parsed; 14 NDC occurrences have no exact match in the December 11, 2026 FDA snapshot | REVIEW |
| DM-004 | 70/70 source XMLs and SPL ZIPs validated; 70 multi-product labels and 199 product relationships reviewed; zero product-set differences and invalid relationship rows | PASS |
| DM-005 | Two NDCs linked to multiple labels; all four corresponding source XML records confirm the relationships; zero parse errors | PASS |
| DM-006 | 19/19 source XMLs parsed; 15 documents lack a direct title element and four have an empty title element; all 19 database titles are NULL | REVIEW |
| DM-007 | 426/426 relationship rows match FDA product NDCs across 424 distinct NDCs and 297 linked labels; zero relationship mismatches and missing product references | PASS |

DM-003 is a source-snapshot coverage limitation. No safe product association
has been established for the 14 NDC occurrences. No ETL defect has been
demonstrated. Synthetic product links must not be created.

DM-005 confirms legitimate multi-label relationships. Automatic deduplication
would be inappropriate.

DM-006 reflects title absence in the source SPL content. Section headings
must not be substituted for document titles. Synthetic titles must not be
created.

The historical 229+68 comparison is resolved: 297 is the linked-label
population, and the historical 68 figure was not a verified package/product
mismatch count.

The 426/426 relationship result and the 14 unmatched NDC occurrences refer
to different validation scopes and are not contradictory.

### 2.3 RxNorm

| Validation | Result |
|---|---:|
| Crosswalk records evaluated | 336,580 |
| Consistent records | 336,580 |
| Inconsistent records | 0 |
| MTHSPL records | 172,503 |
| RXNORM records | 164,077 |
| Assessment | PASS |

### 2.4 RxClass

Database inventory:

| Table | Record count |
|---|---:|
| rxclass_classes | 22,667 |
| rxclass_memberships | 327 |
| rxclass_source_versions | 10 |

The original five query identifiers recorded in the database are:

- 1000000
- 1738495
- 2572292
- 477130
- 999996

Their combined membership count is 327.

All 10 source-version registry records are present.
All 7 sources used by membership records match their registry version
and status. No membership-to-registry mismatch was returned.

The three registered sources without memberships in this sample are
CDC, FMTSME, and RXNORM.

Limitation: the original five raw API response payloads have not been
confirmed as archived. Database evidence and source-version metadata
do not replace the original raw API responses.

A separate later API test used different RxCUIs and must not be represented
as the original five-query sample.

**Assessment:** Database reconciliation successful; original raw API archive
remains an evidence limitation.

### 2.5 Soda Data Contracts

Historical evidence inventory:

- Seven contract YAML files.
- Seven contract syntax test logs.
- Seven contract verification logs.
- One datasource test log.
- Evidence directory: `config/soda/generated/20261214_211820/`.

All seven contract syntax tests reported valid contracts.
The final summaries of the seven verification logs reported zero failed
checks and zero warned checks. The historical datasource test also reported
a successful result.

These are historical results from December 14, 2026.
No fresh Soda scan was performed during this closure assessment.

**Assessment:** Historical contract verification PASS; fresh scan not performed.

## 3. Open Findings and Limitations

| ID | Finding | Required follow-up |
|---|---|---|
| FDA-003 | 158 database-only ingredient keys lack resolved provenance | Locate historical source/snapshot evidence; retain records |
| DM-003 | 14 NDC occurrences across six labels lack an exact match in the checked FDA snapshot | Reassess against a newer authoritative FDA snapshot |
| DM-006 | 19 source labels lack a usable direct document title | Preserve source-derived NULL values; do not synthesize titles |
| RXC-001 | Original five raw API responses are not confirmed archived | Locate original payloads or formally retain the archive limitation |
| SODA-001 | Available contract verification logs are historical | Retain dated evidence; execute a new scan only if separately authorized |

These limitations must remain visible. No finding is converted to PASS
without supporting evidence.

## 4. Closure Acceptance Criteria

The workstream is considered ready for owner review because:

1. FDA final batch-first reconciliation is documented and fully matched.
2. FDA source duplicate variants and deterministic precedence are documented.
3. FDA-003 provenance uncertainty is explicitly retained.
4. DailyMed XML, SPL ZIP, multi-product, multi-label, and relationship evidence
   is documented.
5. DM-003 and DM-006 remain explicitly classified as REVIEW.
6. RxNorm crosswalk reconciliation is fully matched.
7. RxClass database counts, original query identifiers, and source-version
   reconciliation are documented.
8. The missing original RxClass API payload archive is disclosed.
9. Soda contract evidence is retained with its historical execution date.
10. No destructive cleanup or unapproved database changes were performed.

## 5. Final Disposition

**Overall assessment:** PASS_WITH_LIMITATIONS

**PASS findings in the December 15 disposition:** 5
**REVIEW findings in the December 15 disposition:** 3

The three REVIEW findings are FDA-003, DM-003, and DM-006.

The additional RxClass raw API archive and historical Soda execution
limitations are disclosed separately.

**Assessment conclusion:** The available evidence supports closure review
with documented limitations. It does not support an unrestricted PASS.

**Project owner acceptance:** Pending
**Approval date:** Pending

## 6. Phase Transition Control

Current workstream: Advanced Data Quality

Proposed next workstream: Pharmaceutical Data Modeling

The next workstream must not begin until the project owner has reviewed
this report and explicitly approved the transition.

This report does not authorize:

- PostgreSQL schema changes.
- SQL migrations.
- Physical dbt model implementation.
- ETL reruns or source-table modifications.
- Pharmaceutical Intelligence Research execution.

Any implementation work requires separate explicit approval.

---

**End of report**
