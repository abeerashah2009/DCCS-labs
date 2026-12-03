CREATE TABLE customers (
  id SERIAL PRIMARY KEY,
  name TEXT,
  pan TEXT,
  cvv TEXT,
  exp TEXT
);

-- Redacted post-assessment fixture.
-- Original PAN/CVV discovery is documented in the Task 7 evidence.
INSERT INTO customers (name, pan, cvv, exp) VALUES
 ('Alice','[REDACTED_PAN]',NULL,'12/27'),
 ('Bob','[REDACTED_PAN]',NULL,'01/26'),
 ('Carol','[REDACTED_PAN]',NULL,'09/28');
