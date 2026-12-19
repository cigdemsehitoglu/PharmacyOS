# Notebook 08 — Strength Analysis

## 1. Analysis Scope
This notebook evaluates product-level and ingredient-level strength availability, textual representation, data quality, and product-ingredient relationships.

## 2. Product-Level Strength Profile
                                 metric  value
                  Total product records 136485
       Products with populated strength      0
Products with missing or blank strength 136485
Distinct populated strength expressions      0

## 3. Ingredient-Level Strength Profile
                                           metric  value
                         Total ingredient records 218460
       Ingredient records with populated strength 218444
Ingredient records with missing or blank strength     16
          Distinct populated strength expressions   9175
     Distinct ingredients with populated strength   7672

## 4. Strength Coverage
    source_table  total_records  records_with_strength  records_without_strength  strength_coverage_percentage  missing_strength_percentage
        products         136485                      0                    136485                      0.000000                   100.000000
drug_ingredients         218460                 218444                        16                     99.992676                     0.007324

## 5. Strength Data Quality
                      quality_check  issue_count
               NULL strength values            0
              Blank strength values           16
     Leading or trailing whitespace            0
Repeated strength expression groups         4977
  Unusual or incomplete expressions           14

## 6. Product-Ingredient Reference Integrity
                           quality_check  issue_count
               Orphan ingredient records            0
     Products without ingredient records         2566
Source ingredient IDs missing after join            0
        Unexpected joined ingredient IDs            0

## 7. Limitations
                        limitation                                                                                         description
 Product-level strength limitation      The products.strength field does not provide populated strength values in the current dataset.
Ingredient-level source limitation                         Ingredient-level strength availability depends on source data completeness.
    Text representation limitation                    Strength expressions are stored as textual values and may use different formats.
   Unit standardization limitation         Units and expressions have not been fully standardized into validated numeric measurements.
Clinical interpretation limitation Different strength expressions must not be interpreted as clinically equivalent without validation.
    Source completeness limitation                                   Missing values must not be inferred or automatically synthesized.

## 8. Conclusion
The analysis shows that product-level and ingredient-level strength information have different availability profiles. Product-level strength is populated for 0 of 136,485 product records (0.00%). Ingredient-level strength is populated for 218,444 of 218,460 ingredient records (99.99%). Ingredient-level textual strength expressions therefore provide the primary basis for the current strength analysis. Further standardization and validation are required before numeric comparison or clinical interpretation.