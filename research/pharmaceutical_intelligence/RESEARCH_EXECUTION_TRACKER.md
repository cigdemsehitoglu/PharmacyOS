# PharmacyOS — Pharmaceutical Intelligence Research Execution Tracker

## 1. Document Purpose

This tracker records the verified preparation status, implementation
readiness, outstanding requirements, and acceptance evidence for the
Pharmaceutical Intelligence Research workstream.

The authoritative research scope remains:

`research/pharmaceutical_intelligence/README.md`

This tracker supplements that document. It does not replace or modify
the original scope, research requirements, or governance rules.

## 2. Overall Workstream Status

**Readiness preparation status: PARTIALLY COMPLETE**

**Formal analytical research execution: NOT STARTED**

**Formal workstream status: PLANNED — NOT STARTED**

**Research completion: NOT ACCEPTED**

Schema inspection, ERD preparation, dbt scaffolding, Airflow preparation,
and quality-framework work have produced useful readiness evidence.
They must not be represented as completed analytical research.

## 3. Status Definitions

| Status | Meaning |
|---|---|
| COMPLETE | Deliverable has passed its documented acceptance criteria with retained evidence. |
| PARTIALLY COMPLETE | Some required work and evidence exist, but acceptance is incomplete. |
| PARTIALLY READY | Required preparation or infrastructure exists, but execution or validation remains outstanding. |
| PENDING | Work has not been evidenced as started. |
| BLOCKED | Progress depends on an unresolved prerequisite or unavailable data. |
| NOT VERIFIED | The required artifact or execution result has not been inspected. |

A generated file, parsed project, or statically validated workflow
does not by itself establish successful runtime execution.

## 4. Verified Preparation Baseline

### 4.1 PostgreSQL Schema

| Metric | Verified Value |
|---|---:|
| Database | `pharmacyos` |
| Schema | `public` |
| Tables | 21 |
| Views | 0 |
| Columns | 223 |
| Primary key constraints | 21 |
| Primary key columns | 22 |
| Foreign key constraints | 20 |
| Foreign key columns | 20 |
| Composite primary keys | 1 |

The composite primary key is:

`rxclass_classes (class_type, class_id)`

The schema inventory and domain ERD files are maintained under:

`implementation/visualization/erd/`

The current ERD release history and integrity evidence are stored
under its `releases/` directory.

### 4.2 Existing Source Integration

Five source families are registered as implemented:

1. FDA National Drug Code Directory
2. DailyMed Structured Product Label data
3. CMS NPPES
4. NLM RxNorm
5. NLM RxClass

Existing handover evidence includes:

- `research/source_integration/SOURCE_REGISTER.csv`
- `research/source_integration/SOURCE_INVENTORY.md`
- `research/source_integration/DATA_PROVENANCE.md`
- `research/source_integration/INTEGRATION_PLAN.md`

The source register, provenance, limitations, and relationship evidence
must be preserved in downstream research models.

### 4.3 Advanced Data Quality Baseline

Previously accepted ADQ status:

`PASS_WITH_LIMITATIONS`

| Quality Framework | Recorded Evidence |
|---|---|
| ADQ acceptance | 12 PASS / 3 REVIEW / 0 FAIL |
| Soda | 7/7 PASS |
| GX source quality baseline | 10 PASS / 1 REVIEW / 0 FAIL |
| GX source-result checkpoints (2026-12-17) | 5/5 PASS; 35 expectations across FDA, DailyMed, NPPES, RxClass, and RxNorm |
| GX PostgreSQL batch checkpoints | 3/3 PASS on 2026-12-17; repeated 3/3 PASS on 2026-12-18 |

These results establish the previous quality baseline. They do not automatically constitute acceptance of new analytical models.

The five-source checkpoint report was recovered from existing checkpoint summaries and verified context objects. Its detailed original CheckpointResult payload is not included. Acceptance thresholds have not been formally approved; the recorded PASS results must not be interpreted as approval of new quality policies.

Important existing limitations:

- FDA-003: 158 database-only ingredient keys retained for review.
- FDA-005: 1,902 duplicate NDC groups and 2,436 excess rows.
- DM-003: 6 labels and 14 NDC occurrences without an FDA snapshot match.
- DM-006: 19 missing DailyMed titles.
- NPPES primary taxonomy mismatch control was reduced to zero
  after the transformation correction.

### 4.4 dbt Preparation

Existing dbt project:

`implementation/dbt/`

Recorded preparation evidence:

- 21 PostgreSQL sources.
- 21 staging model definitions.
- 161 declared tests:
  - 107 not-null tests.
  - 27 unique tests.
  - 20 relationship tests.
  - 7 singular composite tests.
- Parse validation succeeded.
- Executed dbt test run (2026-12-17): 25/25 test results PASS, with zero failures.
- The recorded run contains test results only; it does not establish successful model materialization or a completed dbt build.
- Intermediate model planning contains 8 models:
  - 5 ready.
  - 1 blocked.
  - 2 requiring review.

**Limitation:** A successful parse is not equivalent to a successful
dbt build, database materialization, or completed analytical test run.

### 4.5 Airflow Preparation

Existing DAG:

`implementation/orchestration/airflow/dags/pharmacyos_pipeline_dag.py`

DAG ID:

`pharmacyos_quality_and_dbt_pipeline`

Recorded preparation evidence:

- 8 task definitions.
- Static DAG tests: 6 passed.
- Airflow 3 import migration and syntax checks passed.
- Failure handling, timeout, retries, and dependency configuration
  are represented in the DAG.
- GitHub Actions workflow file has been created and locally validated.
- Workflow target: Airflow 3.4.1 and Python 3.12.
- The CI workflow contains 7 command stubs.

**Limitations:**

- Local Airflow runtime has not been started.
- The DAG has not been executed in a functioning Airflow deployment.
- Real task execution, logs, retries, and failure recovery have not
  been demonstrated.
- Local workflow-file validation is not proof of a successful
  GitHub Actions run.

### 4.6 Visualization and ERD

The independent ERD module is maintained under:

`implementation/visualization/erd/`

Verified deliverables include:

- One overall PostgreSQL ERD.
- Five domain-level ERDs.
- PNG and SVG versions.
- Six-card local HTML gallery.
- Table, column, PK, and FK inventories.
- Cross-domain FK evidence.
- README and delivery index.
- SHA-256 manifests and release archives.

This is completed schema documentation and visualization work.
It does not imply completion of the Pharmaceutical Intelligence portal.

## 5. Research Deliverable Status

| ID | Deliverable | Current Status | Remaining Work |
|---|---|---|---|
| PI-01 | Research Readiness & Schema Inventory | PARTIALLY COMPLETE | Consolidate source map, entity grains, and target mapping into accepted research documentation. |
| PI-02 | dbt Analytics Engineering Project | PARTIALLY READY | Build and test approved models; generate documentation and lineage. |
| PI-03 | Product Intelligence | PARTIALLY READY | Build reproducible product portfolio and Product 360 analysis. |
| PI-04 | Ingredient Intelligence | PARTIALLY READY | Validate ingredient and combination-product analysis, including reviewed exceptions. |
| PI-05 | Therapeutic Class Intelligence | PARTIALLY READY | Validate class membership relationships and source-backed coverage. |
| PI-06 | Formulation Intelligence | PENDING | Validate strength, dosage form, and route interpretations and analytical metrics. |
| PI-07 | FDA-DailyMed Intelligence | PARTIALLY COMPLETE | Consolidate coverage metrics, relationship evidence, and documented exceptions. |
| PI-08 | Responsible Firm Intelligence | PENDING | Validate responsible-firm identities, product portfolios, and entity review. |
| PI-09 | Supplier & Inventory Intelligence | BLOCKED BY DATA AVAILABILITY | Inspect future operational data availability before defining measurable metrics. |
| PI-10 | PostgreSQL Performance Lab | PENDING | Run four reproducible baseline and optimized query benchmarks. |
| PI-11 | PostgreSQL Search Capabilities | PENDING | Evaluate full-text search, similarity search, and index strategies. |
| PI-12 | Metabase Intelligence Portal | PENDING | Implement and validate the planned five analytical dashboard areas. |
| PI-13 | Apache Airflow Orchestration | PARTIALLY READY | Execute the DAG and validate logs, dependencies, retries, and failure handling. |
| PI-14 | Data Dictionary & Lineage | PARTIALLY READY | Complete accepted definitions, model lineage, source mappings, and metric documentation. |
| PI-15 | Automated Technical Validation | PARTIALLY READY | Complete real dbt tests, SQLFluff evaluation, pytest coverage, and CI execution evidence. |
| PI-16 | Research Findings Report | PENDING | Produce a reproducible, evidence-based consolidated research report. |

## 6. Data Availability and Interpretation Constraints

### 6.1 Existing Operational Tables

The following operational tables were empty in the recorded baseline:

- `suppliers`
- `sales`
- `sale_items`
- `stock_lots`
- `inventory_movements`

Consequently:

- Supplier and inventory metrics must use only available and verified fields.
- Empty tables must not be treated as evidence of zero commercial demand.
- No unsupported sales, consumption, inventory turnover, or supplier
  performance conclusions may be produced.

### 6.2 RxNorm and RxClass

Recorded source volumes include:

- RxNorm concepts: 83,087.
- RxNorm atoms: 248,232.
- RxNorm attributes: 3,391,528.
- RxNorm relationships: 2,600,961.
- RxNorm NDC crosswalk: 444,348 rows.
- RxNorm FDA package crosswalk: 336,580 rows.
- RxClass classes: 22,667.
- RxClass memberships: 327.
- RxClass source versions: 10.

The previous RxClass enrichment used:

- 13 class types.
- 10 relationship sources.
- 5 stratified RxCUI sample values.

The five-value sample must never be presented as complete coverage
of the 13,362-RxCUI research population.

Query RxCUI and returned member RxCUI must remain distinct.
Classification coverage must be measured from actual membership records,
not from the class catalogue size.

### 6.3 Pharmaceutical Metric Interpretation

The following distinctions are mandatory:

- Listed product count is not sales volume.
- Listed product count is not market share.
- NDC listing does not establish FDA approval.
- An exact identifier match does not establish clinical equivalence.
- Recorded inventory is not automatically demand or consumption.
- Candidate matches must not be counted as confirmed relationships
  without independent validation.

### 6.4 Required Relationship Evidence Categories

Preserve these categories independently:

1. Direct Source Assertion.
2. Source-Confirmed Relationship.
3. Exact Identifier Match.
4. Candidate Match.
5. Unmatched.
6. Review Required.

All relationships must retain source provenance and relevant identifier
normalization context.

## 7. Analytical Metric Documentation Standard

Every important metric must document:

1. Metric name.
2. Business definition.
3. SQL calculation logic.
4. Source model.
5. Grain.
6. Inclusion and exclusion criteria.
7. Known limitations.

No metric should be promoted to an accepted dashboard or research
finding without this documentation.

## 8. Research Entry Gates

The following requirements must be resolved or explicitly waived
before full analytical research execution:

| Gate | Requirement | Current Assessment |
|---|---|---|
| G-01 | ADQ release deliverables verified | Existing ADQ acceptance evidence recorded; final release handover must be checked. |
| G-02 | Excel Quality Scorecard verified | VERIFIED — workbook structure and final quality assessment checked. |
| G-03 | Native Power BI deliverable resolved | VERIFIED ? V3 `.pbix` exists, passed archive and report-structure checks, opened in Power BI Desktop, and passed the project owner's visual review. |
| G-04 | HTML dashboard and supporting quality documentation verified | HTML preview preserved; final package should be checked. |
| G-05 | Release files organized and reproducible | ERD release verified; overall portfolio release still requires review. |
| G-06 | Five-source integration handover verified | Source register, inventory, provenance, and integration plan exist; limitations must be carried forward. |
| G-07 | Existing PostgreSQL schema and quality boundaries reviewed | READ-ONLY schema inventory and ERD evidence available. |
| G-08 | Approved development target configured | Must be verified before dbt model builds or migrations. |
| G-09 | Explicit authorization for full research execution | Must be recorded against the resolved entry gates. |

A native Power BI deliverable must not be marked complete merely
because an HTML dashboard preview exists.

The project owner may explicitly approve a documented exception
to an outstanding release prerequisite. Such an exception must
be recorded; it must not be silently assumed.

## 9. Reproducibility and Safety Controls

- Preserve PostgreSQL source tables and validated source datasets.
- Use a dedicated, approved development target for analytical models.
- Protect the existing `public` source schema.
- Do not run database migrations without an approved migration plan.
- Keep dbt credentials outside version-controlled project files.
- Keep Airflow metadata storage separate from PharmacyOS business data.
- Preserve existing Soda source contracts.
- Keep Soda, dbt tests, Great Expectations, and pytest responsibilities distinct.
- Do not install or change system-level infrastructure merely to satisfy
  a proposed architecture.
- Do not commit `.env` files, credentials, API secrets, large raw datasets,
  or local Airflow logs.
- Retain reproducible SQL, test results, execution evidence, and release metadata.

## 10. Recommended Execution Sequence

### Stage A — Readiness Closure

- Verify the final Excel Quality Scorecard.
- Resolve the native Power BI deliverable or record an accepted exception.
- Verify HTML dashboard and quality evidence.
- Verify the ADQ final release package.
- Complete the five-source handover review.
- Confirm research phase authorization.

### Stage B — Analytical Model Implementation

- Verify a dedicated development target.
- Confirm source-to-target mappings and entity grain.
- Implement approved dbt intermediate and core models.
- Build analytical marts.
- Execute generic and custom tests.
- Generate dbt documentation and lineage.

### Stage C — Pharmaceutical Intelligence Research

- Product portfolio and Product 360.
- Ingredient and combination analysis.
- Strength, dosage form, and route intelligence.
- Therapeutic class enrichment.
- FDA-DailyMed relationship analysis.
- Responsible firm intelligence.
- Supplier and inventory feasibility analysis.
- Reproducible SQL research questions.

### Stage D — Performance and Search Engineering

- Four baseline and optimized benchmark scenarios.
- Execution plan analysis.
- Full-text search evaluation.
- Similarity search evaluation.
- Index and database statistics analysis.

### Stage E — Orchestration and Presentation

- Validate the actual Airflow runtime.
- Execute the approved Soda, Great Expectations, and dbt tasks.
- Test retries, failure behavior, dependencies, and logs.
- Build and validate the approved analytical portal.
- Verify metric definitions and dashboard limitations.

### Stage F — Final Research Release

- Consolidate research findings.
- Verify all sixteen deliverables.
- Verify all research acceptance criteria.
- Package reports, SQL, tests, benchmark evidence, and documentation.
- Produce the reproducible final release.

## 11. Research Completion Rule

The Pharmaceutical Intelligence Research workstream must not be
marked COMPLETE until all applicable acceptance criteria in the
authoritative research README have been satisfied or formally
accepted exceptions have been documented.

Preparation evidence is not equivalent to completed research.

A parsed dbt project is not a successful dbt build.
A static Airflow test is not a successful Airflow runtime execution.
A schema ERD is not an analytical research finding.
A dashboard preview is not a completed analytical portal.

## 12. Current Decision

**Current status: PLANNED — NOT STARTED**

Readiness artifacts exist, but formal phase entry remains subject to the authoritative governance requirements.

The next priority is to close and document the research entry gates,
not to create additional infrastructure or modify the source database.

---

*This tracker is an execution-status companion to the authoritative
Pharmaceutical Intelligence Research README. Statuses must be updated
only when new evidence has been verified.*


## 13. Final Phase Authorization Requirements

The authoritative research README, Section 14.5, defines the following
phase-transition conditions:

1. Advanced Data Quality closure.
2. Verification of release deliverables.
3. Review of the Research entry checklist.
4. Communication of the proposed next phase.
5. Explicit approval from the project owner.

Until these requirements are satisfied or applicable exceptions are
formally accepted and recorded, the mandatory workstream status is:

**PLANNED — NOT STARTED**

### Governance Rules

- Preparation artifacts must be distinguished from formal research execution.
- Existing schema inspection does not authorize analytical model deployment.
- Existing dbt scaffolding does not establish successful production or development builds.
- Existing Airflow DAG files do not establish runtime deployment or execution.
- Static workflow validation does not establish successful CI execution.
- Existing ERD deliverables do not establish completion of analytical research.
- No source table or validated dataset may be modified merely to prepare the research plan.
- No analytical mart may be represented as implemented without verified evidence
  and the required authorization.

### Entry Gate Disposition

Every entry gate must have one of these documented outcomes:

- VERIFIED
- OPEN
- BLOCKED
- FORMALLY ACCEPTED EXCEPTION

An accepted exception must identify the requirement, rationale,
scope, approver, and approval date.

### Authorization Record

Before changing the formal workstream status, record:

- Approval decision.
- Approval date.
- Approved scope.
- Resolved prerequisites.
- Accepted exceptions, if any.
- Approved development target.

No authorization date or approval evidence may be inferred.


## 14. Verified Release Evidence Updates

### Excel Quality Scorecard

- Verification date: 2026-12-18
- Workbook: `reports/quality/PharmacyOS_Advanced_Data_Quality_Final.xlsx`
- Workbook size: 2857823 bytes
- Worksheet count: 9
- ZIP package integrity: PASS
- All inspected worksheet structures: PASS
- Markdown summary: `reports/quality/FINAL_QUALITY_SCORECARD_20261215.md`
- Quality assessment: `PASS_WITH_LIMITATIONS`
- Composite weighted score: Not asserted.

The four quality dimensions remain separate:

- Completeness: 99.9984%
- Uniqueness: 100.0000%
- Validity: 100.0000%
- Consistency: 100.0000%

The scope limitations in the original scorecard remain applicable.

### Native Power BI Deliverable ? Verified

- Verification date: 2026-12-19.
- Native report: `implementation/visualization/power_bi/PharmacyOS_Intelligence_Dashboard.v3.pbix`.
- Artifact status: PRESENT.
- File size: 169,779 bytes.
- Archive integrity: PASS ? 53 entries, 234,341 readable bytes, 0 read errors.
- Semantic model artifact: `DataModel` present (124,964 bytes).
- Report definition: PBIR structure detected.
- Report pages: 5.
- Visual definitions: 37.
- Power BI Desktop: opened successfully.
- Visual review: confirmed by the project owner.
- Gate G-03: VERIFIED ? native deliverable resolved.

The native PBIX is a verified portfolio artifact. The HTML dashboard remains a separate supporting snapshot and does not replace the native report.
