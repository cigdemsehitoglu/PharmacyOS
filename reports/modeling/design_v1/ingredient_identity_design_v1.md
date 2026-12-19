# Ingredient Identity and Combination Product Design

**Project:** PharmacyOS
**Version:** 1.0
**Status:** Logical design documented; implementation pending

## 1. Existing Data Profile

- Ingredient records: 218,460
- Products with ingredients: 133,919
- Distinct source ingredient names: 7,675
- Missing strength records: 16
- Homeopathic potency marker records: 61,601

## 2. Exact RxNorm Name Matching

Exact case-insensitive, trimmed-name matches are candidate evidence only.

- RXNORM matched ingredient names: 3,124
- MTHSPL matched ingredient names: 4,167
- Single-concept candidate names: 4,274
- Ambiguous names: 21
- Unmatched names: 3,380

A text match does not independently prove ingredient identity.
RxNorm atom types and concept semantics must be reviewed before
accepting any mapping.

## 3. Product Composition

- Single ingredient products: 101,361
- Multi-component unclassified products: 19,188
- Products with homeopathic potency markers: 13,370

Multiple ingredient rows do not automatically prove a clinically
recognized combination drug. Homeopathic potency markers must remain
separate from conventional strength representations.

## 4. Proposed Logical Components

### Ingredient Concept

A stable internal identity for a canonical ingredient concept.

### Ingredient Source Mapping

Preserves the source name, source vocabulary, RXCUI/RXAUI where
supported, mapping method, evidence, and mapping status.

### Product Ingredient Component

Represents the association between a product and a canonical ingredient,
including source strength and its original representation.

### Strength Representation

Preserves original strength text and, only when safely parsed,
structured amount, numerator, denominator, unit, and basis.

## 5. Mapping Statuses

- DIRECT_SOURCE_ASSERTION
- EXACT_NAME_CANDIDATE
- CONFIRMED
- AMBIGUOUS
- UNMATCHED
- REJECTED
- SUPERSEDED

An exact-name candidate must not automatically become CONFIRMED.

## 6. Required Modeling Rules

1. Preserve source ingredient names exactly.
2. Preserve original strength strings.
3. Do not merge ingredients based only on superficial name similarity.
4. Keep different RXCUIs distinct until semantic equivalence is established.
5. Preserve multiple atom representations for one RXCUI.
6. Retain homeopathic potency markers as source-specific strength evidence.
7. Keep missing-strength cases visible as explicit exceptions.
8. Do not infer active/inactive ingredient role unless the source supports it.

## 7. Existing Table Policy

The existing drug_ingredients table remains unchanged during design.
It continues to serve as the current product-ingredient source association.

Any future canonical ingredient structure must be implemented through
documented, reviewable transformations and migrations.

## 8. Supporting Artifact

ingredient_rxnorm_candidate_audit_v1.csv contains the complete
ingredient-name candidate mapping profile.
