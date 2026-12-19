# PharmacyOS GX and Soda Targeted Overlap Audit

## Evidence

- GX source checks: 11
- Soda source contracts: 7
- Soda check definitions: 50
- SQL runtime context: inspected per GX control

## Targeted control review

### DAILYMED_LABEL_PRODUCT_NULL_KEYS

- GX observed value: 0
- GX current status: PASS
- GX failure status: FAIL
- Candidate relations: dailymed_label_products
- Review decision: POTENTIAL_SAME_SOURCE_ASSERTION
- Rationale: Compare every Soda missing check on the label-product relation with the exact columns tested by the GX SQL.

- Soda: `dailymed_label_products.label_product_id` `missing` — `SAME_TYPE_AND_COLUMN_CANDIDATE`
- Soda: `dailymed_label_products.set_id` `missing` — `SAME_TYPE_AND_COLUMN_CANDIDATE`
- Soda: `dailymed_label_products.product_id` `missing` — `SAME_TYPE_AND_COLUMN_CANDIDATE`
- Soda: `dailymed_label_products.ndc` `missing` — `SAME_TYPE_AND_COLUMN_CANDIDATE`

<details>
<summary>Runtime definition context for DAILYMED_LABEL_PRODUCT_NULL_KEYS</summary>

```text
84:         'REVIEW',
85:         COUNT(*)::bigint,
86:         CASE
87:             WHEN COUNT(*) = 0 THEN 'PASS'
88:             ELSE 'REVIEW'
89:         END
90:     FROM public.dailymed_labels
91:     WHERE title IS NULL OR BTRIM(title) = ''
92:
93:     UNION ALL
94:
95:     SELECT
96:         'DAILYMED_LABEL_PRODUCT_NULL_KEYS',
97:         'FAIL',
98:         COUNT(*)::bigint,
99:         CASE
100:             WHEN COUNT(*) = 0 THEN 'PASS'
101:             ELSE 'FAIL'
102:         END
103:     FROM public.dailymed_label_products
104:     WHERE label_product_id IS NULL
105:        OR set_id IS NULL
106:        OR product_id IS NULL
107:
108:     UNION ALL
```
</details>

### DAILYMED_MISSING_TITLES

- GX observed value: 19
- GX current status: REVIEW
- GX failure status: REVIEW
- Candidate relations: dailymed_labels
- Review decision: POTENTIAL_SAME_SOURCE_ASSERTION
- Rationale: Compare the GX missing-title definition with the Soda missing check on dailymed_labels.title.

- Soda: `dailymed_labels.title` `missing` — `SAME_TYPE_AND_COLUMN_CANDIDATE`

<details>
<summary>Runtime definition context for DAILYMED_MISSING_TITLES</summary>

```text
71:         CASE
72:             WHEN COUNT(*) = 0 THEN 'PASS'
73:             ELSE 'FAIL'
74:         END
75:     FROM public.product_packages pp
76:     LEFT JOIN public.products p
77:         ON p.product_id = pp.product_id
78:     WHERE p.product_id IS NULL
79:
80:     UNION ALL
81:
82:     SELECT
83:         'DAILYMED_MISSING_TITLES',
84:         'REVIEW',
85:         COUNT(*)::bigint,
86:         CASE
87:             WHEN COUNT(*) = 0 THEN 'PASS'
88:             ELSE 'REVIEW'
89:         END
90:     FROM public.dailymed_labels
91:     WHERE title IS NULL OR BTRIM(title) = ''
92:
93:     UNION ALL
94:
95:     SELECT
```
</details>

### NPPES_NPI_DUPLICATES

- GX observed value: 0
- GX current status: PASS
- GX failure status: FAIL
- Candidate relations: nppes_providers
- Review decision: POTENTIAL_SAME_SOURCE_ASSERTION
- Rationale: Compare the NPPES provider NPI uniqueness assertion with the Soda duplicate check.

- Soda: `nppes_providers.npi` `duplicate` — `SAME_TYPE_AND_COLUMN_CANDIDATE`

<details>
<summary>Runtime definition context for NPPES_NPI_DUPLICATES</summary>

```text
112:         'FAIL',
113:         COUNT(*)::bigint,
114:         CASE
115:             WHEN COUNT(*) = 0 THEN 'PASS'
116:             ELSE 'FAIL'
117:         END
118:     FROM public.nppes_providers
119:     WHERE npi IS NULL OR BTRIM(npi) = ''
120:
121:     UNION ALL
122:
123:     SELECT
124:         'NPPES_NPI_DUPLICATES',
125:         'FAIL',
126:         COUNT(*)::bigint,
127:         CASE
128:             WHEN COUNT(*) = 0 THEN 'PASS'
129:             ELSE 'FAIL'
130:         END
131:     FROM (
132:         SELECT npi
133:         FROM public.nppes_providers
134:         GROUP BY npi
135:         HAVING COUNT(*) > 1
136:     ) duplicates
```
</details>

### NPPES_NPI_NULL_KEYS

- GX observed value: 0
- GX current status: PASS
- GX failure status: FAIL
- Candidate relations: nppes_providers, nppes_provider_taxonomies
- Review decision: POTENTIAL_SAME_SOURCE_ASSERTION
- Rationale: Compare the GX SQL relation scope and NPI columns with the Soda missing checks on both provider relations.

- Soda: `nppes_providers.npi` `missing` — `SAME_TYPE_AND_COLUMN_CANDIDATE`
- Soda: `nppes_provider_taxonomies.npi` `missing` — `SAME_TYPE_AND_COLUMN_CANDIDATE`

<details>
<summary>Runtime definition context for NPPES_NPI_NULL_KEYS</summary>

```text
99:         CASE
100:             WHEN COUNT(*) = 0 THEN 'PASS'
101:             ELSE 'FAIL'
102:         END
103:     FROM public.dailymed_label_products
104:     WHERE label_product_id IS NULL
105:        OR set_id IS NULL
106:        OR product_id IS NULL
107:
108:     UNION ALL
109:
110:     SELECT
111:         'NPPES_NPI_NULL_KEYS',
112:         'FAIL',
113:         COUNT(*)::bigint,
114:         CASE
115:             WHEN COUNT(*) = 0 THEN 'PASS'
116:             ELSE 'FAIL'
117:         END
118:     FROM public.nppes_providers
119:     WHERE npi IS NULL OR BTRIM(npi) = ''
120:
121:     UNION ALL
122:
123:     SELECT
```
</details>

### PACKAGE_PRODUCT_ORPHANS

- GX observed value: 0
- GX current status: PASS
- GX failure status: FAIL
- Candidate relations: product_packages
- Review decision: RELATED_BUT_NOT_CONFIRMED_EQUIVALENT
- Rationale: An orphan foreign-key relationship is not automatically equivalent to a Soda invalid-value check. Inspect the Soda allowed-value or reference definition.

- Soda: `product_packages.product_id` `invalid` — `SAME_TYPE_AND_COLUMN_CANDIDATE`

<details>
<summary>Runtime definition context for PACKAGE_PRODUCT_ORPHANS</summary>

```text
56:             ELSE 'FAIL'
57:         END
58:     FROM (
59:         SELECT product_id
60:         FROM public.products
61:         GROUP BY product_id
62:         HAVING COUNT(*) > 1
63:     ) duplicates
64:
65:     UNION ALL
66:
67:     SELECT
68:         'PACKAGE_PRODUCT_ORPHANS',
69:         'FAIL',
70:         COUNT(*)::bigint,
71:         CASE
72:             WHEN COUNT(*) = 0 THEN 'PASS'
73:             ELSE 'FAIL'
74:         END
75:     FROM public.product_packages pp
76:     LEFT JOIN public.products p
77:         ON p.product_id = pp.product_id
78:     WHERE p.product_id IS NULL
79:
80:     UNION ALL
```
</details>

### PRODUCT_ID_DUPLICATES

- GX observed value: 0
- GX current status: PASS
- GX failure status: FAIL
- Candidate relations: products
- Review decision: POTENTIAL_SAME_SOURCE_ASSERTION
- Rationale: Compare the GX product key duplication query with the Soda duplicate check on products.product_id.

- Soda: `products.product_id` `duplicate` — `SAME_TYPE_AND_COLUMN_CANDIDATE`

<details>
<summary>Runtime definition context for PRODUCT_ID_DUPLICATES</summary>

```text
39:         'FAIL' AS failure_status,
40:         COUNT(*)::bigint AS observed_value,
41:         CASE
42:             WHEN COUNT(*) = 0 THEN 'PASS'
43:             ELSE 'FAIL'
44:         END AS check_status
45:     FROM public.products
46:     WHERE product_id IS NULL
47:
48:     UNION ALL
49:
50:     SELECT
51:         'PRODUCT_ID_DUPLICATES',
52:         'FAIL',
53:         COUNT(*)::bigint,
54:         CASE
55:             WHEN COUNT(*) = 0 THEN 'PASS'
56:             ELSE 'FAIL'
57:         END
58:     FROM (
59:         SELECT product_id
60:         FROM public.products
61:         GROUP BY product_id
62:         HAVING COUNT(*) > 1
63:     ) duplicates
```
</details>

### PRODUCT_ID_NULL

- GX observed value: 0
- GX current status: PASS
- GX failure status: FAIL
- Candidate relations: products
- Review decision: POTENTIAL_SAME_SOURCE_ASSERTION
- Rationale: Compare the GX product key null query with the Soda missing check on products.product_id.

- Soda: `products.product_id` `duplicate` — `SAME_RELATION_COLUMN_DIFFERENT_CHECK`

<details>
<summary>Runtime definition context for PRODUCT_ID_NULL</summary>

```text
26: SUITE_NAME = "pharmacyos_source_quality_v1_suite"
27:
28:
29: SOURCE_QUALITY_QUERY = """
30: SELECT
31:     check_name,
32:     failure_status,
33:     observed_value,
34:     check_status
35: FROM (
36:     WITH checks AS (
37:     SELECT
38:         'PRODUCT_ID_NULL' AS check_name,
39:         'FAIL' AS failure_status,
40:         COUNT(*)::bigint AS observed_value,
41:         CASE
42:             WHEN COUNT(*) = 0 THEN 'PASS'
43:             ELSE 'FAIL'
44:         END AS check_status
45:     FROM public.products
46:     WHERE product_id IS NULL
47:
48:     UNION ALL
49:
50:     SELECT
```
</details>

### RXCLASS_MISSING_SAMPLE_SCOPE

- GX observed value: 0
- GX current status: PASS
- GX failure status: FAIL
- Candidate relations: rxclass_memberships
- Review decision: NO_SODA_CONTRACT_FOR_SOURCE
- Rationale: The existing seven Soda contracts do not include the RxClass membership relation.

- Soda: `rxclass_memberships.TABLE` `NO CHECK` — `NO_SODA_CONTRACT_FOR_SOURCE`

<details>
<summary>Runtime definition context for RXCLASS_MISSING_SAMPLE_SCOPE</summary>

```text
155:         'REVIEW',
156:         COUNT(*)::bigint,
157:         CASE
158:             WHEN COUNT(*) = 0 THEN 'PASS'
159:             ELSE 'REVIEW'
160:         END
161:     FROM public.rxnorm_ndc_crosswalk
162:     WHERE ndc_normalized IS NULL
163:
164:     UNION ALL
165:
166:     SELECT
167:         'RXCLASS_MISSING_SAMPLE_SCOPE',
168:         'FAIL',
169:         COUNT(*)::bigint,
170:         CASE
171:             WHEN COUNT(*) = 0 THEN 'PASS'
172:             ELSE 'FAIL'
173:         END
174:     FROM public.rxclass_memberships
175:     WHERE sample_scope IS NULL
176:        OR BTRIM(sample_scope) = ''
177:
178:     UNION ALL
179:
```
</details>

### RXCLASS_MISSING_VERSION_STATUS

- GX observed value: 0
- GX current status: PASS
- GX failure status: FAIL
- Candidate relations: rxclass_memberships
- Review decision: NO_SODA_CONTRACT_FOR_SOURCE
- Rationale: The existing seven Soda contracts do not include the RxClass membership relation.

- Soda: `rxclass_memberships.TABLE` `NO CHECK` — `NO_SODA_CONTRACT_FOR_SOURCE`

<details>
<summary>Runtime definition context for RXCLASS_MISSING_VERSION_STATUS</summary>

```text
169:         COUNT(*)::bigint,
170:         CASE
171:             WHEN COUNT(*) = 0 THEN 'PASS'
172:             ELSE 'FAIL'
173:         END
174:     FROM public.rxclass_memberships
175:     WHERE sample_scope IS NULL
176:        OR BTRIM(sample_scope) = ''
177:
178:     UNION ALL
179:
180:     SELECT
181:         'RXCLASS_MISSING_VERSION_STATUS',
182:         'FAIL',
183:         COUNT(*)::bigint,
184:         CASE
185:             WHEN COUNT(*) = 0 THEN 'PASS'
186:             ELSE 'FAIL'
187:         END
188:     FROM public.rxclass_memberships
189:     WHERE version_status IS NULL
190:        OR BTRIM(version_status) = ''
191: )
192:
193:     SELECT
```
</details>

### RXNORM_CONCEPT_NULL_KEYS

- GX observed value: 0
- GX current status: PASS
- GX failure status: FAIL
- Candidate relations: rxnorm_concepts
- Review decision: NO_SODA_CONTRACT_FOR_SOURCE
- Rationale: The existing seven Soda contracts do not include the RxNorm concepts relation.

- Soda: `rxnorm_concepts.TABLE` `NO CHECK` — `NO_SODA_CONTRACT_FOR_SOURCE`

<details>
<summary>Runtime definition context for RXNORM_CONCEPT_NULL_KEYS</summary>

```text
129:             ELSE 'FAIL'
130:         END
131:     FROM (
132:         SELECT npi
133:         FROM public.nppes_providers
134:         GROUP BY npi
135:         HAVING COUNT(*) > 1
136:     ) duplicates
137:
138:     UNION ALL
139:
140:     SELECT
141:         'RXNORM_CONCEPT_NULL_KEYS',
142:         'FAIL',
143:         COUNT(*)::bigint,
144:         CASE
145:             WHEN COUNT(*) = 0 THEN 'PASS'
146:             ELSE 'FAIL'
147:         END
148:     FROM public.rxnorm_concepts
149:     WHERE rxcui IS NULL OR BTRIM(rxcui) = ''
150:
151:     UNION ALL
152:
153:     SELECT
```
</details>

### RXNORM_CROSSWALK_MISSING_NORMALIZED_NDC

- GX observed value: 0
- GX current status: PASS
- GX failure status: REVIEW
- Candidate relations: rxnorm_ndc_crosswalk
- Review decision: NO_SODA_CONTRACT_FOR_SOURCE
- Rationale: The existing seven Soda contracts do not include the RxNorm NDC crosswalk relation.

- Soda: `rxnorm_ndc_crosswalk.TABLE` `NO CHECK` — `NO_SODA_CONTRACT_FOR_SOURCE`

<details>
<summary>Runtime definition context for RXNORM_CROSSWALK_MISSING_NORMALIZED_NDC</summary>

```text
142:         'FAIL',
143:         COUNT(*)::bigint,
144:         CASE
145:             WHEN COUNT(*) = 0 THEN 'PASS'
146:             ELSE 'FAIL'
147:         END
148:     FROM public.rxnorm_concepts
149:     WHERE rxcui IS NULL OR BTRIM(rxcui) = ''
150:
151:     UNION ALL
152:
153:     SELECT
154:         'RXNORM_CROSSWALK_MISSING_NORMALIZED_NDC',
155:         'REVIEW',
156:         COUNT(*)::bigint,
157:         CASE
158:             WHEN COUNT(*) = 0 THEN 'PASS'
159:             ELSE 'REVIEW'
160:         END
161:     FROM public.rxnorm_ndc_crosswalk
162:     WHERE ndc_normalized IS NULL
163:
164:     UNION ALL
165:
166:     SELECT
```
</details>

## Limitations

- Same type and column is a candidate, not automatic proof of identical SQL semantics.
- Missing and duplicate checks require confirmation of null/blank and composite-key behavior.
- Foreign-key orphan checks are not equivalent to generic invalid-value checks by default.
- RxNorm and RxClass have no source contract among the seven existing Soda contracts.
- No ownership decision is approved by this audit.
- No existing framework controls were modified.
- No database changes were performed.
