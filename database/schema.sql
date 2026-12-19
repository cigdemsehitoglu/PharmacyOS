
-- PharmacyOS Starter Edition
-- PostgreSQL database schema
-- Operational tables + FDA drug catalogue

-- =====================================================
-- 1. PRODUCTS
-- =====================================================

CREATE TABLE IF NOT EXISTS products (
    product_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    ndc VARCHAR(20) UNIQUE,
    product_name TEXT NOT NULL,
    brand_name TEXT,
    generic_name TEXT,
    dosage_form TEXT,
    strength TEXT,
    manufacturer TEXT,
    product_type TEXT,
    route TEXT,
    marketing_category TEXT,
    application_number TEXT,
    spl_id VARCHAR(100),
    marketing_start_date DATE,
    marketing_end_date DATE,
    listing_expiration_date DATE,
    finished BOOLEAN,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================
-- 2. DRUG INGREDIENTS
-- =====================================================

CREATE TABLE IF NOT EXISTS drug_ingredients (
    ingredient_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    product_id BIGINT NOT NULL REFERENCES products(product_id)
        ON DELETE CASCADE,
    ingredient_name TEXT NOT NULL,
    strength TEXT,
    UNIQUE (product_id, ingredient_name, strength)
);

-- =====================================================
-- 3. PRODUCT PACKAGES
-- =====================================================

CREATE TABLE IF NOT EXISTS product_packages (
    package_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    product_id BIGINT NOT NULL REFERENCES products(product_id)
        ON DELETE CASCADE,
    package_ndc VARCHAR(30) UNIQUE,
    description TEXT,
    marketing_start_date DATE,
    sample BOOLEAN
);

-- =====================================================
-- 4. SUPPLIERS
-- =====================================================

CREATE TABLE IF NOT EXISTS suppliers (
    supplier_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    supplier_name VARCHAR(255) NOT NULL,
    contact_name VARCHAR(255),
    email VARCHAR(255),
    phone VARCHAR(50),
    address TEXT,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================
-- 5. STOCK LOTS
-- =====================================================

CREATE TABLE IF NOT EXISTS stock_lots (
    lot_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    product_id BIGINT NOT NULL REFERENCES products(product_id),
    supplier_id BIGINT REFERENCES suppliers(supplier_id),
    lot_number VARCHAR(100) NOT NULL,
    quantity_received INTEGER NOT NULL CHECK (quantity_received > 0),
    quantity_on_hand INTEGER NOT NULL CHECK (quantity_on_hand >= 0),
    unit_cost NUMERIC(12,2) NOT NULL CHECK (unit_cost >= 0),
    received_date DATE NOT NULL DEFAULT CURRENT_DATE,
    expiration_date DATE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (product_id, lot_number),
    CHECK (expiration_date IS NULL OR expiration_date >= received_date),
    CHECK (quantity_on_hand <= quantity_received)
);

-- =====================================================
-- 6. SALES
-- =====================================================

CREATE TABLE IF NOT EXISTS sales (
    sale_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    sale_number VARCHAR(50) NOT NULL UNIQUE,
    sold_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    sale_status VARCHAR(20) NOT NULL DEFAULT 'COMPLETED'
        CHECK (sale_status IN ('COMPLETED', 'VOIDED', 'REFUNDED')),
    payment_method VARCHAR(30),
    total_amount NUMERIC(12,2) NOT NULL DEFAULT 0
        CHECK (total_amount >= 0),
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================
-- 7. SALE ITEMS
-- =====================================================

CREATE TABLE IF NOT EXISTS sale_items (
    sale_item_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    sale_id BIGINT NOT NULL REFERENCES sales(sale_id)
        ON DELETE CASCADE,
    product_id BIGINT NOT NULL REFERENCES products(product_id),
    lot_id BIGINT REFERENCES stock_lots(lot_id),
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price NUMERIC(12,2) NOT NULL CHECK (unit_price >= 0),
    line_total NUMERIC(12,2) GENERATED ALWAYS AS
        (quantity * unit_price) STORED
);

-- =====================================================
-- 8. INVENTORY MOVEMENTS
-- =====================================================

CREATE TABLE IF NOT EXISTS inventory_movements (
    movement_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    product_id BIGINT NOT NULL REFERENCES products(product_id),
    lot_id BIGINT REFERENCES stock_lots(lot_id),
    sale_id BIGINT REFERENCES sales(sale_id),
    movement_type VARCHAR(20) NOT NULL
        CHECK (movement_type IN (
            'RECEIPT', 'SALE', 'ADJUSTMENT', 'RETURN', 'EXPIRY'
        )),
    quantity_change INTEGER NOT NULL CHECK (quantity_change <> 0),
    movement_date TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    notes TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================
-- 9. MIGRATE EXISTING TABLES
-- CREATE TABLE IF NOT EXISTS does not alter existing columns.
-- These statements keep an existing database in sync.
-- =====================================================

ALTER TABLE products
    ALTER COLUMN product_name TYPE TEXT,
    ALTER COLUMN brand_name TYPE TEXT,
    ALTER COLUMN generic_name TYPE TEXT,
    ALTER COLUMN dosage_form TYPE TEXT,
    ALTER COLUMN strength TYPE TEXT,
    ALTER COLUMN manufacturer TYPE TEXT,
    ALTER COLUMN product_type TYPE TEXT,
    ALTER COLUMN route TYPE TEXT,
    ALTER COLUMN marketing_category TYPE TEXT,
    ALTER COLUMN application_number TYPE TEXT;

ALTER TABLE drug_ingredients
    ALTER COLUMN ingredient_name TYPE TEXT,
    ALTER COLUMN strength TYPE TEXT;

-- =====================================================
-- 10. PERFORMANCE INDEXES
-- =====================================================

CREATE INDEX IF NOT EXISTS idx_products_name
    ON products(product_name);

CREATE INDEX IF NOT EXISTS idx_stock_lots_product
    ON stock_lots(product_id);

CREATE INDEX IF NOT EXISTS idx_stock_lots_expiration
    ON stock_lots(expiration_date);

CREATE INDEX IF NOT EXISTS idx_sales_sold_at
    ON sales(sold_at);

CREATE INDEX IF NOT EXISTS idx_sale_items_product
    ON sale_items(product_id);

CREATE INDEX IF NOT EXISTS idx_movements_product_date
    ON inventory_movements(product_id, movement_date);

CREATE INDEX IF NOT EXISTS idx_movements_lot
    ON inventory_movements(lot_id);

CREATE INDEX IF NOT EXISTS idx_ingredients_product
    ON drug_ingredients(product_id);

CREATE INDEX IF NOT EXISTS idx_packages_product
    ON product_packages(product_id);
