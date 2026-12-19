# PharmacyOS Mart Evidence and Limitations

## Verified Core readiness evidence (December 17, 2026)

- All eight Core models passed their row-count and declared-grain checks.
- Product dimension: 136,485 rows; package dimension: 257,248 rows.
- SPL label dimension: 303 rows; DailyMed product-label bridge: 426 rows, 424 distinct products, 297 distinct labels.
- RxNorm concept dimension: 83,087 RXCUIs; package-RxNorm bridge: 336,580 assertions, 164,965 distinct packages, 82,307 distinct products, and 13,362 distinct RXCUIs.
- Every reviewed DailyMed relationship had `EXACT_NDC_MATCH`; document/SPL identifier comparison remains a separate status. The current mart readiness output showed 320 exact identifier comparisons and 106 differences.
- All 336,580 RxNorm crosswalk rows were `DIRECT_SOURCE_NDC_ASSERTION`. This describes provenance/status and is not clinical confirmation.
- Provider-taxonomy bridge: 187,237 rows and 187,237 distinct `(npi, taxonomy_code)` pairs. Preserve the known 2,303 providers without a source-flagged primary association.
- RxNorm attributes: 3,391,518 rows; all have non-null RXCUI and a matching concept in the reviewed preflight. The mart readiness profile observed 25,334 concepts without observed attributes; they must remain in the terminology mart.
- Preferred atom term candidates are stored as a PostgreSQL text array in the Core concept dimension.

## Limitations

- No canonical ingredient identity mapping is approved. `mart_product_composition` remains blocked.
- No governed, persisted run-history source has been implemented for quality checks. `mart_source_quality` remains blocked until quality results can be queried as historical data.
- A current status snapshot must not be described as a trend.
- RxClass content remains a stratified sample and is not complete RXCUI population coverage.
- The NDC crosswalk consists of source assertions, not clinical confirmation.
- The 25,334 concepts without observed attributes are an observed coverage condition, not automatically invalid concepts.
- Products without package links remain in Product 360; the readiness profile showed 136,090 products with packages out of 136,485.


<!-- MARTS_DEPLOYMENT_EVIDENCE_2026-12-17 -->

## Verified deployment and test evidence — 2026-12-17

- Marts views deployed: 5.
- Direct Marts tests: 22.
- Cross-layer reconciliation tests: 3.
- Exact eager test selection: 25.
- Result: **25 PASS / 0 WARN / 0 ERROR / 0 SKIP / 0 NO-OP**.
- Deployment log: `implementation/data_warehouse/audit/MARTS_REPAIR_DEPLOYMENT_20261217_141733.log`.
- Test log: `implementation/data_warehouse/audit/MARTS_TEST_EXECUTION_20261217_141926.log`.
- The broader source quality disposition remains `PASS_WITH_LIMITATIONS`.
