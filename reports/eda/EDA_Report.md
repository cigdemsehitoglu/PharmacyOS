# Cross-Dataset Analysis Report


## 1. Analysis Scope


This report evaluates validated relationships across FDA product, DailyMed label, ingredient, package, and NPPES provider taxonomy datasets.


## 2. Source Dataset Inventory

| table_name | record_count | record_grain |
| --- | --- | --- |
| products | 136485 | Product |
| drug_ingredients | 218460 | Product-ingredient association |
| product_packages | 257248 | Product-package association |
| dailymed_labels | 303 | Label |
| dailymed_label_products | 426 | Label-product association |
| nppes_providers | 112753 | Provider |
| nppes_provider_taxonomies | 187237 | Provider-taxonomy association |


## 3. Relationship Coverage

| relationship | parent_records | matched_parent_records | unmatched_parent_records | coverage_percentage | unmatched_percentage | coverage_status | coverage_rank |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Provider–Taxonomy | 112753 | 112753 | 0 | 100.0 | 0.0 | Complete Coverage | 1 |
| Product–Package | 136485 | 136090 | 395 | 99.71059090742573 | 0.28940909257427555 | Partial Coverage | 2 |
| Product–Ingredient | 136485 | 133919 | 2566 | 98.11993992013774 | 1.8800600798622558 | Partial Coverage | 3 |
| Product–DailyMed Label | 136485 | 424 | 136061 | 0.31065684873795657 | 99.68934315126205 | Partial Coverage | 4 |


## 4. Integrated Data Availability

| available_relationship_count | product_count | percentage |
| --- | --- | --- |
| 0 | 31 | 0.022713118657727956 |
| 1 | 2886 | 2.11451807890977 |
| 2 | 133157 | 97.56163680990585 |
| 3 | 411 | 0.3011319925266513 |


## 5. Key Findings

| finding_category | finding | coverage_percentage |
| --- | --- | --- |
| Product ingredient coverage | 2,566 products may lack ingredient associations. |  |
| Product package coverage | 136,090 products have package records. |  |
| DailyMed product coverage | 424 products are linked to DailyMed labels. |  |
| Provider taxonomy coverage | 112,753 providers have taxonomy associations. |  |
| Relationship coverage | Provider–Taxonomy | 100.0 |
| Relationship coverage | Product–Package | 99.71059090742573 |
| Relationship coverage | Product–Ingredient | 98.11993992013774 |
| Relationship coverage | Product–DailyMed Label | 0.31065684873795657 |


## 6. Limitations

| limitation_area | limitation | analytical_impact | limitation_category | description | source | interpretation | relationship | status | validated_join_key | analytical_conclusion | permitted_use |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Relationship Coverage | Not all parent records have associated child records. | Missing associations must not automatically be interpreted as missing real-world information. | Cross-dataset relationship |  |  |  |  |  |  |  |  |
| Product Identifiers | Product relationships depend on available product_id values. | Records without validated identifiers cannot be reliably linked. | Cross-dataset relationship |  |  |  |  |  |  |  |  |
| DailyMed Coverage | Only products represented in available label-product associations are connected. | Label coverage cannot be generalized to the complete FDA product dataset. | Cross-dataset relationship |  |  |  |  |  |  |  |  |
| Package Granularity | Multiple package records may belong to one product. | Package-level counts must not be reported as unique product counts. | Cross-dataset relationship |  |  |  |  |  |  |  |  |
| Provider Taxonomy | A provider may have multiple taxonomy associations or no primary taxonomy. | Association counts and provider counts must remain separate. | Cross-dataset relationship |  |  |  |  |  |  |  |  |
| Provider-to-Product Linkage | No validated NPPES provider-to-FDA-product relationship exists in the available data. | No provider ownership, manufacturing, distribution, or product attribution can be inferred. | Cross-dataset relationship |  |  |  |  |  |  |  |  |
| Regulatory Interpretation | NDC listing does not independently establish FDA approval. | Product listing status must not be presented as FDA approval. | Cross-dataset relationship |  |  |  |  |  |  |  |  |
|  | NDC interpretation |  | Identifier and referential interpretation | An NDC listing does not independently establish FDA approval. |  |  |  |  |  |  |  |
|  | DailyMed label linkage |  | Identifier and referential interpretation | A label-to-product association does not guarantee complete ingredient extraction. |  |  |  |  |  |  |  |
|  | NPI interpretation |  | Identifier and referential interpretation | An NPI does not establish current licensure or active business operation. |  |  |  |  |  |  |  |
|  | Provider-product relationship |  | Identifier and referential interpretation | No validated relationship between NPPES providers and FDA product records is established. |  |  |  |  |  |  |  |
|  | Taxonomy comparison |  | Identifier and referential interpretation | Provider-level taxonomy fields should be compared with primary association records, not every taxonomy association. |  |  |  |  |  |  |  |
|  | Label linkage |  | Source interpretation |  | DailyMed | A recorded label-product link does not establish complete coverage of all products or all label versions. |  |  |  |  |  |
|  | Ingredient extraction |  | Source interpretation |  | DailyMed | A linked label does not guarantee that every ingredient in the label is represented in the extracted ingredient table. |  |  |  |  |  |
|  | Provider identity |  | Source interpretation |  | NPPES | An NPI identifies a provider record but does not independently prove current licensure or active operation. |  |  |  |  |  |
|  | Taxonomy |  | Source interpretation |  | NPPES | Taxonomy codes describe reported provider classifications and should not be treated as independent licensure verification. |  |  |  |  |  |
|  |  |  | Unestablished relationship |  |  |  | NPPES Provider - FDA Product | Not established |  | The current database does not establish a validated relationship between NPPES providers and FDA product records. | Do not attribute products, manufacturers, distributors, or ownership to providers using the current datasets. |


## 7. Future Recommendations

| priority | recommendation | purpose |
| --- | --- | --- |
| High | Maintain validated primary and foreign key checks | Preserve referential integrity across source tables. |
| High | Improve DailyMed label and product coverage assessment | Identify missing, outdated, or incomplete label associations. |
| High | Keep provider and taxonomy records at separate analytical grains | Prevent provider-level and association-level count errors. |
| Medium | Evaluate authoritative sources for manufacturer and distributor relationships | Avoid unsupported provider-product attribution. |
| Medium | Add source dates and extraction metadata to analytical outputs | Improve reproducibility and source currency assessment. |
| Medium | Automate cross-dataset quality-control checks | Detect future key, coverage, and consistency issues. |