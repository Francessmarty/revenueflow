-- Resolve consistent duplicate domains deterministically. Keep every source row in raw.
CREATE OR REPLACE TABLE core.accounts AS
SELECT lower(regexp_replace(trim(domain), '^www[.]', '', 'i')) AS account,
       min(company) AS company, min(sector) AS sector, min(region) AS region,
       count(*) AS source_rows
FROM raw.accounts GROUP BY 1;

CREATE OR REPLACE TABLE core.inbound AS SELECT DISTINCT * FROM raw.inbound;
CREATE OR REPLACE TABLE core.activity AS SELECT DISTINCT * FROM raw.activity;
