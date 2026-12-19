# PharmacyOS Batch Control Technical Review

Generated: 2026-12-17T19:09:43.399917+00:00

## Scope

- GX-BATCH-001: RxNorm package-match volume
- GX-BATCH-002: DailyMed cross-source coverage
- GX-BATCH-003: RxClass sample-scope and version metadata
- No database queries executed by this inspection.
- No database or GX catalog changes performed.

## Model inventory

| Model | Status | Lines | File | SHA-256 |
|---|---|---:|---|---|
| `int_rxnorm_package_match` | FOUND | 39 | `implementation\dbt\models\intermediate\int_rxnorm_package_match.sql` | `e86a82045f14885469c133248355290f88f21e070c42e7975cb79005bae845d2` |
| `int_dailymed_label_product` | FOUND | 45 | `implementation\dbt\models\intermediate\int_dailymed_label_product.sql` | `ca0c12cf7b22f07aedaa33e1119dd58958f93ff672c1216c8c0b5e5391c5fa22` |
| `int_rxclass_membership` | FOUND | 47 | `implementation\dbt\models\intermediate\int_rxclass_membership.sql` | `37b1106b2552beec844d2532d6b4aade8b3aa9723835ff1ac3f86bdc8911c362` |

## Baseline metric inventory

| Source | Metric | Value | Unit | Numerator | Denominator |
|---|---|---:|---|---:|---:|
| RXNORM | `RXNORM_INTERMEDIATE_MATCH_ROWS` | 336580 | rows | 336580 |  |
| RXNORM | `RXNORM_FDA_PACKAGE_CROSSWALK_ROWS` | 336580 | rows | 336580 |  |
| RXNORM | `RXNORM_PACKAGE_CROSSWALK_DISTINCT_CONCEPTS` | 13362 | distinct_rxcui | 13362 |  |
| RXNORM | `RXNORM_FDA_PACKAGES_REPRESENTED` | 164965 | distinct_packages | 164965 |  |
| DAILYMED | `DAILYMED_LABEL_ROWS` | 303 | rows | 303 |  |
| DAILYMED | `DAILYMED_LABEL_LINK_COVERAGE_PCT` | 98.0198 | percent | 297 | 303 |
| DAILYMED | `DAILYMED_PRODUCT_ID_RESOLUTION_PCT` | 100.0000 | percent | 426 | 426 |
| DAILYMED | `DAILYMED_NORMALIZED_NDC_MATCH_PCT` | 100.0000 | percent | 426 | 426 |
| RXCLASS | `RXCLASS_MEMBERSHIP_ROWS` | 327 | rows | 327 |  |
| RXCLASS | `RXCLASS_DISTINCT_QUERY_RXCUIS` | 5 | distinct_rxcui | 5 |  |
| RXCLASS | `RXCLASS_DISTINCT_MEMBER_RXCUIS` | 16 | distinct_rxcui | 16 |  |
| RXCLASS | `RXCLASS_MISSING_SAMPLE_SCOPE_ROWS` | 0 | rows | 0 | 327 |
| RXCLASS | `RXCLASS_MISSING_SOURCE_VERSION_ROWS` | 0 | rows | 0 | 327 |
| RXCLASS | `RXCLASS_MISSING_VERSION_STATUS_ROWS` | 0 | rows | 0 | 327 |

## Complete model SQL

## Model: `int_rxnorm_package_match`

File: `implementation\dbt\models\intermediate\int_rxnorm_package_match.sql`
Line count: 39
SHA-256: `e86a82045f14885469c133248355290f88f21e070c42e7975cb79005bae845d2`

```sql
{{ config(materialized='view', schema='intermediate') }}

select
    cw.crosswalk_id,
    cw.package_id,
    cw.product_id,
    cw.ndc_assertion_id,
    cw.fda_package_ndc_raw,
    cw.fda_ndc_normalized,
    cw.rxnorm_ndc_raw,
    cw.rxnorm_ndc_normalized,
    cw.rxnorm_rxcui,
    cw.evidence_source,
    cw.match_method,
    cw.match_status,
    cw.source_release_date,
    cw.loaded_at,
    pp.package_ndc as source_package_ndc,
    p.ndc as source_product_ndc,
    case
        when pp.package_id is null then 'PACKAGE_NOT_FOUND'
        else 'PACKAGE_MATCHED'
    end as package_match_status,
    case
        when p.product_id is null then 'PRODUCT_NOT_FOUND'
        else 'PRODUCT_MATCHED'
    end as product_match_status,
    case
        when pp.package_ndc is null or cw.fda_package_ndc_raw is null
            then 'NOT_COMPARABLE'
        when pp.package_ndc = cw.fda_package_ndc_raw
            then 'EXACT_RAW_NDC_MATCH'
        else 'RAW_NDC_DIFFERENCE'
    end as package_ndc_evidence_status
from {{ ref('stg_public__rxnorm_fda_package_crosswalk') }} cw
left join {{ ref('stg_public__product_packages') }} pp
    on cw.package_id = pp.package_id
left join {{ ref('stg_public__products') }} p
    on cw.product_id = p.product_id
```

## Model: `int_dailymed_label_product`

File: `implementation\dbt\models\intermediate\int_dailymed_label_product.sql`
Line count: 45
SHA-256: `ca0c12cf7b22f07aedaa33e1119dd58958f93ff672c1216c8c0b5e5391c5fa22`

```sql
{{ config(materialized='view', schema='intermediate') }}

select
    lp.label_product_id,
    lp.set_id,
    lp.product_id,
    lp.ndc as relationship_ndc,
    l.document_id,
    l.title as label_title,
    l.published_date,
    l.manufacturer as label_manufacturer,
    l.category as label_category,
    l.source_filename,
    l.loaded_at as label_loaded_at,
    p.ndc as product_ndc,
    p.product_name,
    p.brand_name,
    p.generic_name,
    p.manufacturer as product_manufacturer,
    p.spl_id as product_spl_id,
    case
        when l.set_id is null then 'LABEL_NOT_FOUND'
        else 'LABEL_MATCHED'
    end as label_match_status,
    case
        when p.product_id is null then 'PRODUCT_NOT_FOUND'
        else 'PRODUCT_MATCHED'
    end as product_match_status,
    case
        when lp.ndc is null or p.ndc is null then 'NOT_COMPARABLE'
        when lp.ndc = p.ndc then 'EXACT_NDC_MATCH'
        else 'NDC_DIFFERENCE'
    end as ndc_match_status,
    case
        when l.document_id is null or p.spl_id is null
            then 'NOT_COMPARABLE'
        when l.document_id = p.spl_id
            then 'EXACT_SPL_IDENTIFIER_MATCH'
        else 'SPL_IDENTIFIER_DIFFERENCE'
    end as document_id_product_spl_id_status
from {{ ref('stg_public__dailymed_label_products') }} lp
left join {{ ref('stg_public__dailymed_labels') }} l
    on lp.set_id = l.set_id
left join {{ ref('stg_public__products') }} p
    on lp.product_id = p.product_id
```

## Model: `int_rxclass_membership`

File: `implementation\dbt\models\intermediate\int_rxclass_membership.sql`
Line count: 47
SHA-256: `37b1106b2552beec844d2532d6b4aade8b3aa9723835ff1ac3f86bdc8911c362`

```sql
{{ config(materialized='view', schema='intermediate') }}

select
    m.membership_id,
    m.query_rxcui,
    m.member_rxcui,
    m.member_name,
    m.member_tty,
    m.class_type,
    m.class_id,
    m.class_name as membership_class_name,
    m.class_url as membership_class_url,
    m.rela,
    m.rela_source,
    m.source_version as membership_source_version,
    m.version_status as membership_version_status,
    m.sample_scope,
    m.retrieved_at,
    c.class_name as registry_class_name,
    c.class_url as registry_class_url,
    c.source_endpoint,
    c.retrieved_at as class_registry_retrieved_at,
    sv.source_version as registry_source_version,
    sv.version_status as registry_version_status,
    sv.retrieved_at as source_version_registry_retrieved_at,
    case
        when c.class_id is null then 'CLASS_NOT_FOUND'
        else 'CLASS_MATCHED'
    end as class_match_status,
    case
        when sv.rela_source is null then 'SOURCE_VERSION_NOT_FOUND'
        else 'SOURCE_VERSION_MATCHED'
    end as source_version_match_status,
    case
        when sv.source_version is null or m.source_version is null
            then 'NOT_COMPARABLE'
        when sv.source_version = m.source_version
            then 'SOURCE_VERSION_MATCH'
        else 'SOURCE_VERSION_DIFFERENCE'
    end as source_version_comparison_status
from {{ ref('stg_public__rxclass_memberships') }} m
left join {{ ref('stg_public__rxclass_classes') }} c
    on m.class_type = c.class_type
   and m.class_id = c.class_id
left join {{ ref('stg_public__rxclass_source_versions') }} sv
    on m.rela_source = sv.rela_source
   and m.source_version = sv.source_version
```


## Related dbt YAML

### YAML for `int_rxnorm_package_match`

File: `implementation\dbt\models\intermediate\schema.yml`

```yaml
version: 2

models:
  - name: int_product_package
    description: "Package-grain model preserving package records and product match status."
    columns:
      - name: package_id
        tests:
          - not_null
          - unique
      - name: product_id
        tests:
          - not_null
          - relationships:
              arguments:
                to: ref('stg_public__products')
                field: product_id

  - name: int_dailymed_label_product
    description: "DailyMed label-product relationships with separate NDC and SPL identifier evidence."
    columns:
      - name: label_product_id
        tests:
          - not_null
          - unique
      - name: set_id
        tests:
          - not_null
          - relationships:
              arguments:
                to: ref('stg_public__dailymed_labels')
                field: set_id
      - name: product_id
        tests:
          - not_null
          - relationships:
              arguments:
                to: ref('stg_public__products')
                field: product_id

  - name: int_rxnorm_package_match
    description: "Package-level FDA and RxNorm NDC assertions with source evidence retained."
    columns:
      - name: crosswalk_id
        tests:
          - not_null
          - unique
      - name: package_id
        tests:
          - not_null
          - relationships:
              arguments:
                to: ref('stg_public__product_packages')
                field: package_id
      - name: product_id
        tests:
          - not_null
          - relationships:
              arguments:
                to: ref('stg_public__products')
                field: product_id

  - name: int_rxclass_membership
    description: "RxClass membership records with class and source-version registry evidence."
    columns:
      - name: membership_id
        tests:
          - not_null
          - unique
      - name: class_type
        tests:
          - not_null
      - name: class_id
        tests:
          - not_null
```

### YAML for `int_dailymed_label_product`

File: `implementation\dbt\models\intermediate\schema.yml`

```yaml
version: 2

models:
  - name: int_product_package
    description: "Package-grain model preserving package records and product match status."
    columns:
      - name: package_id
        tests:
          - not_null
          - unique
      - name: product_id
        tests:
          - not_null
          - relationships:
              arguments:
                to: ref('stg_public__products')
                field: product_id

  - name: int_dailymed_label_product
    description: "DailyMed label-product relationships with separate NDC and SPL identifier evidence."
    columns:
      - name: label_product_id
        tests:
          - not_null
          - unique
      - name: set_id
        tests:
          - not_null
          - relationships:
              arguments:
                to: ref('stg_public__dailymed_labels')
                field: set_id
      - name: product_id
        tests:
          - not_null
          - relationships:
              arguments:
                to: ref('stg_public__products')
                field: product_id

  - name: int_rxnorm_package_match
    description: "Package-level FDA and RxNorm NDC assertions with source evidence retained."
    columns:
      - name: crosswalk_id
        tests:
          - not_null
          - unique
      - name: package_id
        tests:
          - not_null
          - relationships:
              arguments:
                to: ref('stg_public__product_packages')
                field: package_id
      - name: product_id
        tests:
          - not_null
          - relationships:
              arguments:
                to: ref('stg_public__products')
                field: product_id

  - name: int_rxclass_membership
    description: "RxClass membership records with class and source-version registry evidence."
    columns:
      - name: membership_id
        tests:
          - not_null
          - unique
      - name: class_type
        tests:
          - not_null
      - name: class_id
        tests:
          - not_null
```

### YAML for `int_rxclass_membership`

File: `implementation\dbt\models\intermediate\schema.yml`

```yaml
version: 2

models:
  - name: int_product_package
    description: "Package-grain model preserving package records and product match status."
    columns:
      - name: package_id
        tests:
          - not_null
          - unique
      - name: product_id
        tests:
          - not_null
          - relationships:
              arguments:
                to: ref('stg_public__products')
                field: product_id

  - name: int_dailymed_label_product
    description: "DailyMed label-product relationships with separate NDC and SPL identifier evidence."
    columns:
      - name: label_product_id
        tests:
          - not_null
          - unique
      - name: set_id
        tests:
          - not_null
          - relationships:
              arguments:
                to: ref('stg_public__dailymed_labels')
                field: set_id
      - name: product_id
        tests:
          - not_null
          - relationships:
              arguments:
                to: ref('stg_public__products')
                field: product_id

  - name: int_rxnorm_package_match
    description: "Package-level FDA and RxNorm NDC assertions with source evidence retained."
    columns:
      - name: crosswalk_id
        tests:
          - not_null
          - unique
      - name: package_id
        tests:
          - not_null
          - relationships:
              arguments:
                to: ref('stg_public__product_packages')
                field: package_id
      - name: product_id
        tests:
          - not_null
          - relationships:
              arguments:
                to: ref('stg_public__products')
                field: product_id

  - name: int_rxclass_membership
    description: "RxClass membership records with class and source-version registry evidence."
    columns:
      - name: membership_id
        tests:
          - not_null
          - unique
      - name: class_type
        tests:
          - not_null
      - name: class_id
        tests:
          - not_null
```


## GX catalog excerpt

```yaml
catalog_version: 1
status: DESIGN_ONLY
owner: great_expectations

ownership_boundaries:
  soda: Source-level contracts and source monitoring.
  dbt: Transformed-model keys, not-null rules, relationships, and SQL model invariants.
  great_expectations: Batch-level volume drift, distribution monitoring, and cross-source analytical acceptance criteria.
  pytest: Python transformation and matching logic.

checks:
  - check_id: GX-BATCH-001
    suite_name: pharmacyos_batch_volume_monitoring
    asset: intermediate.int_rxnorm_package_match
    grain: one row per crosswalk_id
    purpose: Detect unexpected batch-volume drift between approved runs.
    expectation_family: table_row_count_between
    lower_bound: null
    upper_bound: null
    threshold_status: PENDING_APPROVED_BASELINE
    execution_status: NOT_IMPLEMENTED

  - check_id: GX-BATCH-002
    suite_name: pharmacyos_cross_source_coverage_monitoring
    asset: intermediate.int_dailymed_label_product
    grain: one row per label_product_id
    purpose: Monitor the proportion of source relationships with comparable NDC and SPL identifier evidence.
    expectation_family: column_proportion_or_metric_range
    lower_bound: null
    upper_bound: null
    threshold_status: PENDING_EVIDENCE_POLICY
    execution_status: NOT_IMPLEMENTED

  - check_id: GX-BATCH-003
    suite_name: pharmacyos_rxclass_sample_scope_monitoring
    asset: intermediate.int_rxclass_membership
    grain: one row per membership_id
    purpose: Confirm reports retain the sample-scope designation and do not present the sample as complete RxCUI coverage.
    expectation_family: batch_metadata_and_distribution
    lower_bound: null
    upper_bound: null
    threshold_status: PENDING_APPROVED_POLICY
    execution_status: NOT_IMPLEMENTED

notes:
  - No numeric thresholds are invented in this catalog.
  - The RxClass source is currently a stratified sample; this check does not imply complete source coverage.
  - DailyMed exact NDC relationships and document/SPL identifier corroboration are separate evidence dimensions.
  - Activate checks only after suite design, batch definitions, validation definitions, checkpoints, and result retention are reviewed.
```

## GX connection setup excerpt

## bootstrap.py

```python
0006:
0007: import great_expectations as gx
0008: from dotenv import load_dotenv
0009: from sqlalchemy import URL, create_engine, text
0010:
0011:
0018: ENV_PATH = PROJECT_ROOT / ".env"
0019:
0020: CONNECTION_ENV = "PHARMACYOS_GX_POSTGRES_CONNECTION_STRING"
0021: DATASOURCE_NAME = "pharmacyos_postgres"
0022:
0023: PROBE_ASSET_NAME = "pharmacyos_readonly_connection_probe"
0032:         )
0033:
0034:     load_dotenv(ENV_PATH, override=True)
0035:
0036:     required_variables = [
0037:         "DB_HOST",
0055:     port = int(os.environ.get("DB_PORT", "5432"))
0056:
0057:     connection_url = URL.create(
0058:         drivername="postgresql+psycopg2",
0059:         username=os.environ["DB_USER"],
0060: [REDACTED SENSITIVE CONFIGURATION]
0063:         database=os.environ["DB_NAME"],
0064:         query={
0065:             "options": "-c default_transaction_read_only=on"
0066:         },
0067:     )
0068:
0071:     )
0072:
0073:     os.environ[CONNECTION_ENV] = connection_string
0074:
0075:     return connection_url
0076:
0088:
0089: def verify_readonly_connection(connection_url):
0090:     connection_string = os.environ[CONNECTION_ENV]
0091:
0092:     engine = create_engine(
0093:         connection_string,
0102:             ).scalar_one()
0103:
0104:             transaction_read_only = connection.execute(
0105:                 text("SHOW transaction_read_only")
0106:             ).scalar_one()
0107:
0108:             default_transaction_read_only = connection.execute(
0109:                 text("SHOW default_transaction_read_only")
0110:             ).scalar_one()
0111:
0112:             if database_name != "pharmacyos":
0115:                 )
0116:
0117:             if str(transaction_read_only).lower() != "on":
0118:                 raise RuntimeError(
0119:                     "The database transaction is not read-only."
0120:                 )
0121:
0122:             if str(default_transaction_read_only).lower() != "on":
0123:                 raise RuntimeError(
0124:                     "The default database transaction mode is not read-only."
0125:                 )
0127:             return {
0128:                 "database": database_name,
0129:                 "transaction_read_only": str(transaction_read_only),
0130:                 "default_transaction_read_only": str(
0131:                     default_transaction_read_only
0132:                 ),
0133:             }
0134:
0143:         return context.data_sources.get(DATASOURCE_NAME), False
0144:
0145:     datasource = context.data_sources.add_postgres(
0146:         name=DATASOURCE_NAME,
0147:         connection_string="${" + CONNECTION_ENV + "}",
0148:     )
0149:
0150:     return datasource, True
0155:         "SELECT "
0156:         "current_database() AS database_name, "
0157:         "current_setting('transaction_read_only') "
0158:         "AS transaction_read_only"
0159:     )
0160:
0161:     try:
0200:             ),
0201:             gx.expectations.ExpectColumnValuesToBeInSet(
0202:                 column="transaction_read_only",
0203:                 value_set=["on"],
0204:             ),
0205:         ],
0356:
0357:     placeholder_present = (
0358:         "${" + CONNECTION_ENV + "}"
0359:     ) in config_content
0360:
0361:     print("\nCONFIGURATION SECURITY")
0376:     print("FILE_DATA_CONTEXT: PASS")
0377:     print("POSTGRESQL_DATASOURCE: PASS")
0378:     print("READ_ONLY_DATABASE_SESSION: PASS")
0379:     print("GX_BATCH: PASS")
0380:     print("EXPECTATION_SUITE: PASS")
0381:     print("READ_ONLY_SMOKE_VALIDATION: PASS")
0382:
0383:     print("DATABASE_MODIFIED: False")
0384:     print("MIGRATIONS_EXECUTED: False")
```

## run_source_quality.py

```python
0010:
0011: from bootstrap import (
0012:     CONNECTION_ENV,
0013:     DATASOURCE_NAME,
0014:     RESULTS_DIR,
0015:     create_gx_context,
0267:         with engine.connect() as connection:
0268:             readonly = connection.execute(
0269:                 text("SHOW transaction_read_only")
0270:             ).scalar_one()
0271:
0272:             if str(readonly).lower() != "on":
```


## Implementation constraints

- Preserve the read-only PostgreSQL connection.
- Do not invent threshold values.
- Confirm each model's actual grain and denominator.
- Treat the five-RXCUI RxClass sample as a sample, not complete coverage.
- Keep existing Soda contracts and dbt tests unchanged.
- Keep expectation catalog DESIGN_ONLY until policy approval.
