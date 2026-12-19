# Core Model Grain and Evidence Contracts

## Dimensions

### `dim_drug_product`
- Grain: one row per `product_id`.
- Source: `stg_public__products`.
- Preserve NDC, product names, dosage form, strength, manufacturer text, marketing data, and source activity flags.
- Do not infer manufacturer organization identity.

### `dim_drug_package`
- Grain: one row per `package_id`.
- Source: `int_product_package`.
- Keep `product_id` as the parent product key.
- Do not collapse package NDC into product NDC.

### `dim_spl_label`
- Grain: one row per `set_id`.
- Source: `stg_public__dailymed_labels`.
- `document_id` is descriptive evidence and is not assumed unique.
- A missing title is retained; no title is synthesized.

### `dim_rxnorm_concept`
- Grain: one row per `rxcui`.
- Source: concept rows plus RXCUI-level aggregates of atoms and attributes.
- Preserve declared concept atom count separately from observed atom row count.
- Preserve preferred atom term candidates rather than selecting an arbitrary label.
- Attributes are summarized by RXCUI; source attribute rows are not joined directly to concept rows.

### `dim_healthcare_provider`
- Grain: one row per `provider_id`; NPI is also unique in the reviewed source.
- Source: `stg_public__nppes_providers`.
- Preserve provider-level taxonomy fields as source attributes.
- Do not infer a primary taxonomy where the source association does not flag one.

## Bridges

### `bridge_product_label`
- Grain: one row per `label_product_id`.
- Parents: `dim_spl_label` by `set_id`; `dim_drug_product` by `product_id`.
- Preserve relationship NDC, product NDC, label document ID, product SPL ID, and their separate status fields.
- Exact NDC match is not equivalent to SPL identifier corroboration or clinical confirmation.

### `bridge_package_rxnorm`
- Grain: one row per `crosswalk_id`.
- Parents: `dim_drug_package` by `package_id`, `dim_drug_product` by `product_id`, and `dim_rxnorm_concept` by `rxcui`.
- Preserve raw and normalized NDCs, evidence source, match method/status, and source release date.
- Source crosswalk assertions are not automatically clinically verified.
- Run the RXCUI coverage preflight before deployment.

### `bridge_provider_taxonomy`
- Grain: one row per `taxonomy_id`; unique natural association `(npi, taxonomy_code)`.
- Parent: `dim_healthcare_provider` by NPI/provider ID.
- Preserve `is_primary_taxonomy` exactly as supplied.
- The known 2,303 provider cases without a primary taxonomy association remain explicit; never assign a primary taxonomy automatically.

## Cross-layer invariants

- Source `public` tables are not altered by Core models.
- Model joins must preserve the declared grain.
- All parent-child joins must pass orphan checks before dbt tests are activated.
- Source evidence, identifiers, and release metadata remain available to downstream marts.
