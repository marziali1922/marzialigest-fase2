
-- Dati di esempio minimi
INSERT INTO ingredients(name,uom_id,active)
VALUES ('Farina 00',(SELECT id FROM uom WHERE code='g'),true)
ON CONFLICT DO NOTHING;
