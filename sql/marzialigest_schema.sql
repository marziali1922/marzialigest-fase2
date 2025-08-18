
-- Schema minimo per MarzialiGest (compatibile con i modelli)
CREATE TABLE IF NOT EXISTS uom (
  id   SERIAL PRIMARY KEY,
  code TEXT UNIQUE NOT NULL,
  name TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS users (
  id SERIAL PRIMARY KEY,
  email TEXT UNIQUE NOT NULL,
  name TEXT NOT NULL,
  role TEXT NOT NULL DEFAULT 'viewer',
  password_hash TEXT NOT NULL,
  created_at TIMESTAMPTZ DEFAULT NOW()
);
CREATE TABLE IF NOT EXISTS ingredients (
  id SERIAL PRIMARY KEY,
  name TEXT UNIQUE NOT NULL,
  uom_id INT NOT NULL REFERENCES uom(id),
  active BOOLEAN NOT NULL DEFAULT TRUE
);
CREATE TABLE IF NOT EXISTS recipes (
  id SERIAL PRIMARY KEY,
  name TEXT UNIQUE NOT NULL,
  output_qty NUMERIC(12,3) NOT NULL,
  output_uom_id INT NOT NULL REFERENCES uom(id)
);
CREATE TABLE IF NOT EXISTS stock_movements (
  id SERIAL PRIMARY KEY,
  ingredient_id INT NOT NULL REFERENCES ingredients(id),
  movement TEXT NOT NULL,
  qty NUMERIC(14,3) NOT NULL,
  note TEXT,
  created_at TIMESTAMPTZ DEFAULT NOW()
);
INSERT INTO uom(code,name) VALUES ('g','grammo') ON CONFLICT DO NOTHING;
INSERT INTO uom(code,name) VALUES ('ml','millilitro') ON CONFLICT DO NOTHING;
INSERT INTO uom(code,name) VALUES ('pz','pezzo') ON CONFLICT DO NOTHING;
