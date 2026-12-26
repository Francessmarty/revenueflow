CREATE OR REPLACE TABLE decisions.inbound AS
SELECT i.*, coalesce(a.company, i.domain) AS company,
 CASE WHEN request='support' THEN 'Support'
      WHEN c.domain IS NOT NULL AND request='upgrade' THEN 'Account management'
      WHEN c.domain IS NOT NULL THEN 'Customer success'
      WHEN request='demo' THEN 'Sales review'
      WHEN request='partnership' THEN 'Partnerships'
      ELSE 'Human triage' END AS owner
FROM core.inbound i LEFT JOIN core.accounts a ON i.domain=a.account
LEFT JOIN raw.customers c ON i.domain=c.domain;

CREATE OR REPLACE TABLE decisions.customers AS
WITH health AS (
 SELECT a.company, c.*, round(100.0*used/seats,1) AS utilisation,
 CASE WHEN urgent_cases>0 THEN 'Resolve support cases'
      WHEN invoice='overdue' THEN 'Review billing'
      WHEN renewal_days<=14 THEN 'Review renewal' END AS risk
 FROM raw.customers c JOIN core.accounts a ON a.account=c.domain
)
SELECT *, CASE WHEN risk IS NOT NULL THEN 'Retention'
               WHEN used>=seats THEN 'Expansion' ELSE 'Monitor' END AS lane,
          coalesce(risk, CASE WHEN used>=seats THEN 'Discuss more seats' ELSE 'Monitor' END) AS action
FROM health;
