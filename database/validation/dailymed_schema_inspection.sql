
-- PharmacyOS
-- DailyMed Schema Inspection
-- Read-only metadata inspection.

-- CHECK 1: Columns in DailyMed tables

SELECT
    table_name,
    ordinal_position,
    column_name,
    data_type
FROM information_schema.columns
WHERE table_schema = 'public'
  AND table_name IN (
      'dailymed_labels',
      'dailymed_label_products'
  )
ORDER BY table_name, ordinal_position;


-- CHECK 2: Foreign key relationships involving DailyMed tables

SELECT
    tc.table_name,
    kcu.column_name,
    ccu.table_name AS referenced_table,
    ccu.column_name AS referenced_column,
    tc.constraint_name
FROM information_schema.table_constraints tc
JOIN information_schema.key_column_usage kcu
    ON tc.constraint_name = kcu.constraint_name
   AND tc.table_schema = kcu.table_schema
JOIN information_schema.constraint_column_usage ccu
    ON ccu.constraint_name = tc.constraint_name
   AND ccu.table_schema = tc.table_schema
WHERE tc.constraint_type = 'FOREIGN KEY'
  AND tc.table_schema = 'public'
  AND (
      tc.table_name IN (
          'dailymed_labels',
          'dailymed_label_products'
      )
      OR ccu.table_name IN (
          'dailymed_labels',
          'dailymed_label_products'
      )
  )
ORDER BY tc.table_name, kcu.column_name;
