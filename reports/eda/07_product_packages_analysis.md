# Product Packages Analysis

## 1. Analysis Overview
This report examines package-level records, package identifiers, product relationships, package attributes, and data quality.

## 2. Package Portfolio Profile
                     metric       value
      total_package_records 257248.0000
       distinct_package_ids 257248.0000
      distinct_package_ndcs 257248.0000
   distinct_linked_products 136090.0000
package_records_per_product      1.8903

## 3. Package Identifier Quality
             quality_metric  issue_count
        missing_package_ids            0
           zero_package_ids            0
       negative_package_ids            0
duplicate_package_id_groups            0
        missing_product_ids            0
       missing_package_ndcs            0

## 4. Package-to-Product Relationships
                         metric       value
  products_with_package_records 136090.0000
products_with_multiple_packages  48883.0000
   products_with_single_package  87207.0000
   maximum_packages_per_product     63.0000
   average_packages_per_product      1.8903

## 5. Package Attribute Completeness
           attribute  available_count  missing_count  missing_percentage
          package_id           257248              0                0.00
          product_id           257248              0                0.00
         package_ndc           257248              0                0.00
         description           257248              0                0.00
marketing_start_date           257248              0                0.00
              sample           220049          37199               14.46

## 6. Product Type Distribution
                product_type_group  package_record_count  distinct_product_count  package_percentage
           HUMAN PRESCRIPTION DRUG                120845                   56263               46.98
                    HUMAN OTC DRUG                 93761                   56553               36.45
                   BULK INGREDIENT                 30099                   15183               11.70
       DRUG FOR FURTHER PROCESSING                  7371                    5318                2.87
       NON-STANDARDIZED ALLERGENIC                  4252                    2156                1.65
                 PLASMA DERIVATIVE                   420                     302                0.16
           STANDARDIZED ALLERGENIC                   272                     125                0.11
                           VACCINE                   184                     150                0.07
                  CELLULAR THERAPY                    26                      22                0.01
LICENSED VACCINE BULK INTERMEDIATE                    10                      10                0.00
ANIMAL DRUG FOR FURTHER PROCESSING                     8                       8                0.00

## 7. Manufacturer Package Distribution
                        manufacturer_group  package_record_count  distinct_products  distinct_package_ids  package_percentage
                      Bryant Ranch Prepack                 16189               4331                 16189                6.29
              Hahnemann Laboratories, INC.                 15411               4403                 15411                5.99
                          Proficient Rx LP                  6174               1748                  6174                2.40
                  A-S Medication Solutions                  5231               2841                  5231                2.03
                  Aurobindo Pharma Limited                  3730               1488                  3730                1.45
                         REMEDYREPACK INC.                  2919               1645                  2919                1.13
  Aphena Pharma Solutions - Tennessee, LLC                  2880                794                  2880                1.12
            Preferred Pharmaceuticals Inc.                  2564                829                  2564                1.00
                        Asclemed USA, Inc.                  2490                650                  2490                0.97
                  Greer Laboratories, Inc.                  2376               1328                  2376                0.92
               PD-Rx Pharmaceuticals, Inc.                  2169                818                  2169                0.84
                                    Boiron                  2119               2041                  2119                0.82
                Zydus Lifesciences Limited                  2057                729                  2057                0.80
               NuCare Pharmaceuticals,Inc.                  1757               1008                  1757                0.68
       Sun Pharmaceutical Industries, Inc.                  1652                680                  1652                0.64
The Procter & Gamble Manufacturing Company                  1520                794                  1520                0.59
              Camber Pharmaceuticals, Inc.                  1418                604                  1418                0.55
              Hahnemann Laboratories, Inc.                  1416                404                  1416                0.55
           Alembic Pharmaceuticals Limited                  1374                507                  1374                0.53
              Alembic Pharmaceuticals Inc.                  1328                498                  1328                0.52

## 8. Key Findings
                        finding  result
          Total package records  257248
           Distinct package IDs  257248
 Distinct non-null package NDCs  257248
  Products with package records  136090
Products with multiple packages   48883
 Products with a single package   87207
      Manufacturers represented    9895

## 9. Limitations
0. Source coverage: The analysis reflects records available in the extracted product_packages and products tables at extraction time.
1. Package NDC interpretation: Package NDC values and product-level NDC values represent different identifier levels and should not be assumed to match.
2. Package descriptions: Description values are source-provided text and may vary in format, detail, and completeness.
3. Marketing dates: Marketing start dates do not independently establish current commercial availability or active market status.
4. Product attributes: Package-level comparisons inherit the completeness and classification limitations of the linked product records.
5. Operational inventory: The package dataset does not represent live pharmacy stock, supplier availability, sales, or inventory movements.
6. Regulatory interpretation: NDC and package records alone do not establish FDA approval or guarantee current regulatory status.

## 10. Conclusion

PRODUCT PACKAGES ANALYSIS — CONCLUSION

The analysis examined 257,248 package records
associated with 136,090 distinct products.

The dataset contains 257,248 distinct package IDs
and 257,248 distinct non-null package NDC values.

The package-to-product relationship analysis identified
48,883 products with more than one
package record and 87,207 products
with exactly one package record.

The package identifier and attribute quality assessments provide
a structured view of identifier integrity and field completeness.

Package distributions were examined across product types,
dosage forms, routes of administration, and manufacturers.

These findings describe the structure and coverage of the
available package reference data. They should not be interpreted
as evidence of live inventory, commercial availability, or
regulatory approval.


## 11. Visualization Inventory
                                    file_name  file_size_kb  file_exists
            07_1_1_package_portfolio_size.png         83.77         True
 07_1_2_packages_per_product_distribution.png         89.15         True
     07_1_3_top_products_by_package_count.png        191.93         True
             07_1_4_package_count_boxplot.png        109.71         True
      07_1_5_package_description_coverage.png         65.28         True
   07_1_6_package_marketing_date_coverage.png         67.43         True
            07_2_1_package_ndc_uniqueness.png         68.50         True
          07_2_2_package_ndc_completeness.png         62.51         True
   07_2_3_package_ndc_length_distribution.png         65.32         True
   07_2_4_package_identifier_completeness.png         81.59         True
          07_3_1_packages_by_product_type.png        154.49         True
           07_3_2_packages_by_dosage_form.png        155.81         True
                 07_3_3_packages_by_route.png        212.46         True
07_3_4_top_manufacturers_by_package_count.png        234.38         True
     07_4_1_package_attribute_missingness.png        100.07         True
        07_4_2_package_identifier_quality.png        107.89         True
       07_4_3_product_reference_integrity.png        109.35         True
         07_4_4_package_attribute_quality.png        134.55         True
            07_4_5_marketing_date_quality.png         93.75         True
  07_4_6_package_description_completeness.png         70.25         True