-- One current work item per ticket, customer or responding account.
CREATE OR REPLACE TABLE serving.tasks AS
SELECT 'case/'||ticket AS task_id, domain, 'Inbound' AS lane, owner AS action FROM decisions.inbound
UNION ALL SELECT 'customer/'||domain, domain, lane, action FROM decisions.customers WHERE lane!='Monitor'
UNION ALL SELECT DISTINCT 'response/'||domain, domain, 'Outbound', 'Review positive reply'
FROM core.activity WHERE event='positive_reply'
AND NOT EXISTS (SELECT 1 FROM raw.people p WHERE p.domain=core.activity.domain AND p.opt_out='yes');
CREATE UNIQUE INDEX task_identity ON serving.tasks(task_id);
