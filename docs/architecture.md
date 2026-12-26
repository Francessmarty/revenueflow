# Data model and operating limits

| Input under samples/ | Grain | Handling |
|---|---|---|
| accounts.csv | Source record | Strip www, trim and lowercase domain, group accounts |
| people.csv | Buyer | Prefer operations roles and break ties by name |
| signals.csv | One observation per domain | Supply a fictional reason to engage |
| inbound.csv | Ticket | Collapse exact repeats, reject conflicting task identities |
| customers.csv | One subscription per domain | Use seats, cases, renewal horizon and billing state |
| activity.csv | Event ID | Ignore exact duplicates and reject conflicting event IDs |
| approvals.csv | One decision per account | Accept approved or rejected for one available channel |

Use canonical lowercase domains in related files. Only accounts.csv accepts alternative domain spellings. The example assumes consistent company attributes across duplicates and takes the lexical minimum. It does not resolve unrelated companies sharing a domain.

## Execution contract

1. sql/01_ingest.sql and engine/runner.py load raw tables and reconcile core identities, tickets and activities.
2. sql/02_outbound.sql excludes existing customers, opt-outs, previous engagement and inbound ownership. Accounts without evidence need research. The public edition reads evidence from disk.
3. sql/03_lifecycle.sql routes inbound requests and assigns a primary customer action. Urgent cases take precedence over billing, renewal and capacity in this scenario.
4. engine/drafts.py generates sequences and checks simulated human decisions. A profile is required for LinkedIn. A known invalid address is excluded. No channel leads to manual review.
5. sql/05_crm.sql creates a local task projection with stable keys. No external API is invoked.
6. engine/runner.py checks invariants and publishes the local review and CRM tables as CSV alongside a JSON snapshot. Input CSVs are authoritative. Edits to exported CSVs are overwritten.

## Recovery and scope

The engine fingerprints source CSVs, SQL and engine modules. Unchanged runs reuse completed work. A changed fingerprint triggers a full recomputation. Incremental reuse is at the dataset level. Each stage commits alongside its checkpoint. A failed stage rolls back and records a failure. Changes to inputs during execution require another run.

The runtime database holds the latest tables and stage history. During a partial run different tables may represent different stages. Read the validated snapshot for reporting. Export files are individually replaced. There is no transaction across multiple files. Use one writer per runtime directory.

The public example assumes trusted fictional CSVs and is intended for local use. It has no public web endpoint for submissions, live research, CRM credentials, sending service, n8n workflows, proprietary scoring or production deployment. Customer and inbound tasks have distinct identities. Positive responses trigger review rather than opportunity creation.
