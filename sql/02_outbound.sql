CREATE OR REPLACE TABLE decisions.outbound AS
WITH ranked AS (
 SELECT *, row_number() OVER (PARTITION BY domain ORDER BY
     CASE WHEN role='Operations' THEN 0 ELSE 1 END, person) AS preference
 FROM raw.people
)
SELECT a.*, s.observation, p.person, p.role, p.mailbox, p.verification, trim(p.profile) AS profile,
 CASE WHEN c.domain IS NOT NULL THEN 'Existing customer'
      WHEN EXISTS (SELECT 1 FROM raw.people h WHERE h.domain=a.account AND h.opt_out='yes') THEN 'Opted out'
      WHEN EXISTS (SELECT 1 FROM core.activity h WHERE h.domain=a.account) THEN 'Prior engagement'
      WHEN EXISTS (SELECT 1 FROM core.inbound h WHERE h.domain=a.account) THEN 'Inbound owner'
      WHEN s.observation IS NULL THEN 'Research needed'
      WHEN p.person IS NULL THEN 'Find buyer'
      WHEN nullif(trim(p.profile),'') IS NULL AND
          (nullif(trim(p.mailbox),'') IS NULL OR coalesce(p.verification,'')='invalid') THEN 'Manual review'
      ELSE 'Prepare drafts' END AS disposition
FROM core.accounts a LEFT JOIN raw.customers c ON c.domain=a.account
LEFT JOIN ranked p ON p.domain=a.account AND p.preference=1
LEFT JOIN raw.signals s ON s.domain=a.account;
