# Materialization Policy

1. Keep source relations untouched.
2. Use views for staging by default.
3. Use views for intermediate models during initial implementation and review.
4. Use views for core models where feasible. A table is allowed only when a documented performance or snapshot requirement justifies it.
5. Evaluate large RxNorm transformations for incremental materialization only after measuring runtime, update semantics, and reproducibility.
6. Materialize marts only after KPI definitions, grain, consumer requirements, and refresh behavior are approved.
7. Any materialization change must include before/after row-count checks, uniqueness/grain checks, and rollback/rebuild instructions.

No model should be promoted to table or incremental solely because its source table is large.
