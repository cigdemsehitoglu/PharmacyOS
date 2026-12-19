# NDC Identity and Normalization Design

**Project:** PharmacyOS
**Version:** 1.0
**Status:** Design decision documented; implementation pending

## 1. Identity Levels

Product-level NDC and package-level NDC are distinct identifiers.
They must not be treated as interchangeable.

## 2. Observed Source Representations

- Product NDC formats: 5-3, 5-4, and 4-4.
- Package NDC formats: 5-3-2, 5-4-1, and 4-4-2.
- RxNorm source assertions include 11-digit representations and
  three-segment representations.
- FDA package crosswalk values retain the original segmented value
  alongside an 11-digit normalized comparison representation.

## 3. Verified Crosswalk Consistency

- Crosswalk records inspected: 336,580.
- FDA package raw-value mismatches: 0.
- RxNorm raw-value mismatches: 0.
- RxNorm normalized-value mismatches: 0.
- Package-product identity mismatches: 0.

## 4. Structural Exceptions

The following package NDC values do not match the expected
three-numeric-segment pattern:

- 02
- 47848-026-XX

These values must be retained unchanged and classified for review.
No guessed correction or automatic deletion is permitted.

## 5. Target Modeling Principles

1. Preserve the original NDC value from every source.
2. Separate product-level and package-level NDC identities.
3. Retain segment-level representations where available.
4. Store normalized comparison values separately from raw identifiers.
5. Record the normalization rule and rule version.
6. Preserve source system and source record provenance.
7. Distinguish structurally valid, unresolved, and rejected values.
8. Never infer clinical equivalence from string normalization alone.

## 6. Proposed Logical Components

- NDC Identifier: identifier level and parsed segment structure.
- NDC Source Assertion: original source representation and source record.
- NDC Normalization Result: normalized representation and rule version.
- NDC Relationship Evidence: evidence supporting cross-source association.

These are proposed logical components, not implemented database tables.

## 7. Implementation Status

No existing NDC values or production tables have been modified.
Normalization implementation requires separate tests for each source format.
