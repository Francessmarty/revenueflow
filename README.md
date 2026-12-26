# RevenueFlow Engine

### Automated SQL-Powered GTM & Revenue Intelligence System

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-Data%20Engineering-336791)
![DuckDB](https://img.shields.io/badge/DuckDB-Analytics-FFF000?logo=duckdb&logoColor=black)
![Salesforce](https://img.shields.io/badge/Salesforce-CRM-00A1E0?logo=salesforce&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Containerised-2496ED?logo=docker&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Analytics-FF4B4B?logo=streamlit&logoColor=white)
![n8n](https://img.shields.io/badge/n8n-Automation-EA4B71?logo=n8n&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-CI%2FCD-2088FF?logo=githubactions&logoColor=white)

**Who needs attention, why, and what should happen next?**

RevenueFlow is an integrated revenue intelligence system I designed and engineered to coordinate outbound acquisition, inbound qualification, customer expansion and retention through a unified data infrastructure.

It combines data engineering, commercial research, evidence-based qualification, CRM automation and revenue analytics to support decisions throughout the customer lifecycle.

[Architecture](#system-architecture) · [Revenue Intelligence](#revenue-intelligence) · [Engineering Results](#engineering-results) · [Run the Demo](#run-the-public-demo) · [Documentation](#technical-documentation)

---

## Implementation at a glance

| 31,605 | 9,396 | 8,279 | 29/29 |
|:---:|:---:|:---:|:---:|
| Source records | Unified accounts | Contacts | Pipeline stages completed |

| 5 | 96 | 27 | 4 |
|:---:|:---:|:---:|:---:|
| Database schemas | Database tables | Analytical views | Revenue lifecycle functions |

*Recorded engineering results from the original private implementation.*

![RevenueFlow Inbound Intelligence](docs/screenshots/private-engine/03_inbound_intelligence.png)

*Inbound qualification, request verification, commercial review and Salesforce routing.*

> [!NOTE]
> This repository contains an executable public reference implementation using fictional datasets and independently designed business rules. Selected screenshots demonstrate the original private engine. Proprietary commercial logic, operational data and credentials remain private.

---

## The business problem

Revenue teams frequently operate across disconnected prospecting tools, spreadsheets, CRM platforms, billing systems and customer support applications.

This fragmentation can lead to inconsistent qualification, duplicated outreach, delayed follow-ups, overlooked expansion opportunities and preventable customer churn.

I built RevenueFlow to connect these commercial workflows through shared account identities, coordinated automation and traceable decisions.

| Revenue function | Business objective |
|---|---|
| **Outbound acquisition** | Identify relevant accounts, commercial signals and decision-makers. |
| **Inbound qualification** | Validate, assess and route incoming enquiries. |
| **Customer expansion** | Identify adoption trends and potential upsell or cross-sell opportunities. |
| **Retention and renewal** | Identify customer risks and prioritise intervention. |

### A practical example

A distribution company has exhausted its software subscription capacity while experiencing two unresolved priority support issues.

RevenueFlow identifies the expansion opportunity, prioritises support intervention and prevents the existing customer from entering acquisition outreach.

You can reproduce this scenario using the fictional **Lumen Transit** account in the public demonstration.

---

## System architecture

The original engine uses Python for orchestration, SQL for commercial calculations and DuckDB for centralised data management. Operational outcomes feed back into the analytical infrastructure.

```mermaid
flowchart TD

    subgraph Inputs["Data and Commercial Inputs"]
        A["Account and job discovery"]
        B["Commercial research"]
        C["Inbound enquiries"]
        D["Billing, usage and support"]
    end

    subgraph Data["Data Engineering"]
        E["Python orchestration"]
        F["SQL transformation and identity resolution"]
        G[("Unified DuckDB database")]
    end

    subgraph Intelligence["Revenue Intelligence"]
        H["Outbound"]
        I["Inbound"]
        J["Expansion"]
        K["Retention"]
    end

    subgraph Operations["Commercial Operations"]
        L["Buyer intelligence and outreach"]
        M["Google Sheets and human review"]
        N["CRM eligibility and reverse ETL"]
        O["Salesforce and Flow Builder"]
    end

    subgraph Reporting["Analytics and Feedback"]
        P["Activity reconciliation"]
        Q["SQL analytical views"]
        R["Streamlit dashboard"]
    end

    A --> E
    B --> E
    C --> E
    D --> E

    E --> F --> G

    G --> H
    G --> I
    G --> J
    G --> K

    H --> L --> M
    I --> N
    J --> N
    K --> N

    M --> P
    P --> N
    N --> O
    O --> P
    P --> G

    G --> Q --> R
```

<details>
<summary><strong>Explore the technology stack and architectural decisions</strong></summary>

<br>

| Technology | Engineering responsibility |
|---|---|
| Python | Orchestration, integrations and failure recovery |
| SQL | Transformation, reconciliation and commercial calculations |
| DuckDB | Data persistence and analytical processing |
| Tavily and Exa | Commercial research and evidence discovery |
| BeautifulSoup | Website content extraction |
| AI-assisted processing | Selective interpretation of commercial evidence |
| Google Sheets API | Outreach approval and activity management |
| Google Drive | Solution blueprint delivery |
| Salesforce API | CRM synchronisation and reverse ETL |
| Salesforce Flow Builder | Commercial workflow automation |
| n8n | Workflow coordination |
| Streamlit | Interactive revenue analytics |
| Docker Compose | Containerised execution |
| GitHub Actions | Automated testing and container validation |

### Architectural principles

- Central execution through `python main.py`.
- Shared account and contact identities.
- Automated schema management and SQL execution.
- Persistent processing checkpoints.
- Incremental processing and duplicate prevention.
- Evidence-backed commercial decisions.
- Bounded external research expenditure.
- Human approval before outreach.
- Separation of operational and simulated outcomes.

</details>

---

## Revenue intelligence

### Outbound acquisition

RevenueFlow combines account-led and job-led discovery, commercial research, buyer qualification and personalised multichannel outreach preparation.

Messages are reviewed and sent manually. Engagement outcomes are reconciled with DuckDB and eligible relationships are synchronised with Salesforce.

![Outbound Intelligence](docs/screenshots/private-engine/02_outbound_intelligence.png)

*Private implementation — email and LinkedIn activity tracking. The current outreach sample is too small to establish reliable conversion performance.*

<details>
<summary><strong>Explore outbound processing and human approval controls</strong></summary>

<br>

```mermaid
flowchart TD
    A["Account discovery"] --> B["Identity resolution"]
    B --> C["Account fit assessment"]
    C --> D["Commercial evidence collection"]
    D --> E["Signal consolidation"]
    E --> F["Account qualification"]
    F --> G["Buyer research and qualification"]
    G --> H["Outreach strategy"]
    H --> I["Contact enrichment"]
    I --> J["Email and LinkedIn preparation"]
    J --> K["Human review"]
    K --> L["Manual outreach"]
    L --> M["Activity reconciliation"]
    M --> N["Eligible Salesforce synchronisation"]
```

| Contact condition | Operational response |
|---|---|
| Verified email | Prepare email outreach |
| Unverified email and LinkedIn available | Prepare alternative drafts and require verification |
| Missing email and LinkedIn available | Prepare LinkedIn outreach |
| No usable contact channel | Human review |
| Opted-out contact | Suppress outreach |
| Existing customer | Route to customer lifecycle management |

The private engine also supports company-specific solution blueprints, contact prioritisation, follow-up scheduling and outreach history preservation.

</details>

### Inbound qualification

Incoming enquiries are validated, reconciled against existing account identities and routed according to their commercial requirements.

| 12 | 12 | 7 | 11 |
|:---:|:---:|:---:|:---:|
| Submissions | Verified requests | Qualified sales requests | Verified Salesforce tasks |

*Results from controlled inbound validation scenarios.*

<details>
<summary><strong>Explore inbound qualification and routing</strong></summary>

<br>

```mermaid
flowchart TD
    A["Website enquiry"] --> B["Submission validation"]
    B --> C["Identity resolution"]
    C --> D{"Relationship and request type"}

    D --> E["New commercial enquiry"]
    D --> F["Existing customer"]
    D --> G["Duplicate submission"]
    D --> H["Insufficient information"]

    E --> I["Qualification and routing"]
    F --> J["Customer lifecycle review"]
    G --> K["Duplicate prevention"]
    H --> L["Human review"]

    I --> M["Salesforce workflow"]
    J --> M
    L --> M
```

A verified request represents a reconciled submission. Opportunity creation and realised revenue require separate commercial evidence.

</details>

### Customer expansion and retention

Subscription utilisation, product adoption, billing behaviour and support activity are evaluated together to identify appropriate customer interventions.

<table>
<tr>
<th width="50%">Expansion intelligence</th>
<th width="50%">Retention intelligence</th>
</tr>
<tr>
<td>
<img src="docs/screenshots/private-engine/04_expansion_intelligence.png" alt="Expansion intelligence dashboard" width="100%">
</td>
<td>
<img src="docs/screenshots/private-engine/05_retention_intelligence.png" alt="Retention intelligence dashboard" width="100%">
</td>
</tr>
</table>

| 29 | 9 | 8 | 7 | 6 |
|:---:|:---:|:---:|:---:|:---:|
| Customers assessed | Expansion eligible | High risk | Renewal accounts | Overdue accounts |

*Simulated customer data. Classifications may overlap. Recommendations demonstrate decision-making capabilities without claiming realised revenue or prevented churn.*

---

## Salesforce automation

The private engine uses reverse ETL and Salesforce Flow Builder to translate eligible commercial decisions into operational records, follow-up tasks and customer lifecycle actions.

![Salesforce Flow Builder](docs/screenshots/private-engine/08a_salesforce_flowoverview.png)

<details>
<summary><strong>View Salesforce routing, decision controls and duplicate prevention</strong></summary>

<br>

### Commercial routing

![Salesforce Routing](docs/screenshots/private-engine/08b_salesforce_flow_routing.png)

### Decision controls

![Salesforce Decision Controls](docs/screenshots/private-engine/08c_salesforce_decision_control.png)

The integration supports:

- Account and contact synchronisation.
- Commercial engagement history.
- Inbound enquiry routing.
- Customer expansion and retention interventions.
- Renewal and billing follow-up.
- Duplicate-task prevention.
- Synchronisation verification.

A positive response can justify a follow-up task. Opportunity creation remains subject to additional commercial qualification.

</details>

---

## Engineering results

### Qualification performance

| 15,940 | 48.77 ms | 20.50 |
|:---:|:---:|:---:|
| Account evaluations | Average time per evaluation | Evaluations per second |

![Qualification Performance](docs/screenshots/private-engine/07_qualification_performance.png)

*Measured across recent qualification runs, including repeated account assessments. These figures describe qualification-stage performance rather than complete external research throughput.*

<details>
<summary><strong>View database architecture and data engineering evidence</strong></summary>

<br>

### Database architecture

| Schema | Responsibility | Tables | Views |
|---|---|---:|---:|
| `raw` | Original source records | 6 | 0 |
| `core` | Standardised business entities | 14 | 0 |
| `intelligence` | Commercial assessments and recommendations | 55 | 0 |
| `serving` | Operational outputs and analytics | 11 | 27 |
| `pipeline_system` | Execution history and metadata | 10 | 0 |
| **Total** | | **96** | **27** |

![Database Architecture](docs/screenshots/private-engine/12_database_architecture.png)

### Selected data volumes

| Data entity | Recorded volume |
|---|---:|
| Raw source records | 31,605 |
| Unified accounts | 9,396 |
| Contacts | 8,279 |
| Commercial events | 98 |
| ICP assessment records | 154,769 |
| Account signals | 95 |
| Account qualification records | 7,615 |
| Outreach sequences | 36 |
| Revenue actions | 63 |

Assessment records can include multiple evaluations of the same account.

### Data quality

![Data Quality](docs/screenshots/private-engine/01_data_quality.png)

### Source reconciliation

![Source Reconciliation](docs/screenshots/private-engine/06_source_reconciliation.png)

Selected reconciliation results include:

- 860 historical lead records uniquely matched.
- 882 external account profiles uniquely matched within the displayed dataset.
- 29 demonstration customer accounts uniquely matched.
- 585 accounts containing research evidence at the recorded checkpoint.

Identity resolution and research coverage are measured separately.

</details>

<details>
<summary><strong>View successful 29-stage end-to-end execution</strong></summary>

<br>

The original private engine completed an integrated execution on 26 December 2026.

| Validation area | Recorded result |
|---|---|
| Database validation | Passed |
| Data ingestion and transformation | Completed |
| Identity resolution | Completed |
| Commercial research | Completed |
| Account and buyer qualification | Completed |
| Contact verification | Completed |
| Outreach preparation | Completed |
| Customer intelligence | Completed |
| Inbound qualification | Completed |
| Salesforce synchronisation | Completed |
| Activity reconciliation | Completed |
| Revenue analytics | Completed |
| Database audit | Passed |
| Automated outreach sending | Disabled |
| **Overall execution** | **29/29 completed** |

### Pipeline validation report

![End-to-End Validation](docs/screenshots/private-engine/10b_end_to_end_validation.png)

### Original execution log

![Live Engine Execution](docs/screenshots/private-engine/10a_live_engine_execution.png)

Business exceptions can remain on hold following successful technical execution. These controls prevent ineligible commercial actions from being processed automatically.

</details>

<details>
<summary><strong>View Docker architecture and GitHub Actions validation</strong></summary>

<br>

### Containerised architecture

| Component | Responsibility |
|---|---|
| Revenue analytics | Pipeline execution and analytical processing |
| Inbound service | Website submissions and request processing |
| Streamlit | Revenue intelligence reporting |
| n8n | Workflow automation and coordination |

![Docker Services](docs/screenshots/private-engine/09_docker_services.png)

*Selected container statuses from the private Docker environment.*

### Continuous integration

![GitHub Actions](docs/screenshots/private-engine/11a_github_actions_cicd.png)

| Private workflow job | Outcome | Duration |
|---|---|---:|
| Security | Passed | 12 seconds |
| Container validation | Passed | 6 minutes 16 seconds |

![Container Validation](docs/screenshots/private-engine/11b_container_validation.png)

The public implementation includes a separate GitHub Actions workflow configured to run automated tests, build the Docker image, validate dashboard availability and compare container results with native execution.

</details>

---

## Run the public demo

The public edition provides six coordinated processing stages, a persistent DuckDB database, simulated operational integrations and a five-page interactive dashboard.

**No external research credits, Salesforce credentials or Google API subscriptions are required.**

### Quick start

Clone or download this repository and open the project root.

Using Python 3.12 on macOS or Linux:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

Launch the dashboard:

```bash
python -m streamlit run dashboard.py --server.address 127.0.0.1 --server.port 8512
```

After starting the application, open `http://127.0.0.1:8512` in your local browser.

### Expected demonstration results

| 14 | 5 | 6 | 4 | 11 |
|:---:|:---:|:---:|:---:|:---:|
| Unique accounts | Inbound cases | Customers | Outreach sequences | Simulated CRM tasks |

![Public RevenueFlow Dashboard](docs/screenshots/public-demo/03_data_quality.png)

<details>
<summary><strong>Explore all five public dashboard pages</strong></summary>

<br>

### Outbound and inbound intelligence

<table>
<tr>
<th width="50%">Outbound</th>
<th width="50%">Inbound</th>
</tr>
<tr>
<td>
<img src="docs/screenshots/public-demo/04_outbound.png" alt="Public outbound dashboard" width="100%">
</td>
<td>
<img src="docs/screenshots/public-demo/05_inbound.png" alt="Public inbound dashboard" width="100%">
</td>
</tr>
</table>

### Customer expansion and retention

<table>
<tr>
<th width="50%">Expansion</th>
<th width="50%">Retention</th>
</tr>
<tr>
<td>
<img src="docs/screenshots/public-demo/06_expansion.png" alt="Public expansion dashboard" width="100%">
</td>
<td>
<img src="docs/screenshots/public-demo/07_retention.png" alt="Public retention dashboard" width="100%">
</td>
</tr>
</table>

### Reproducible commercial scenarios

| Scenario | Expected behaviour |
|---|---|
| Duplicate Bayline domain | Fifteen source rows resolve to fourteen accounts |
| Parcel Studio has an unverified email | Manual verification and LinkedIn alternative |
| Ferry Works has no email address | LinkedIn outreach is prepared |
| Orchid Routing has opted out | Acquisition outreach is suppressed |
| Duplicate inbound request R03 | One operational task is created |
| Lumen Transit has urgent support issues | Retention takes priority over expansion |
| A positive reply is imported twice | One corresponding follow-up task is retained |

</details>

<details>
<summary><strong>View public engine execution and automated testing</strong></summary>

<br>

### Engine execution

![Public Engine Execution](docs/screenshots/public-demo/01_engine_execution.png)

### Automated tests

```bash
python -m unittest discover -s tests -v -b
```

![Automated Testing](docs/screenshots/public-demo/02_automated_tests.png)

All 13 automated tests passed during the recorded local validation.

The test suite covers identity reconciliation, channel selection, duplicate prevention, customer suppression, approval restrictions, inbound routing, retention prioritisation, incremental execution, failure recovery and dashboard rendering.

</details>

<details>
<summary><strong>View Windows installation and Docker instructions</strong></summary>

<br>

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
python -m streamlit run dashboard.py --server.address 127.0.0.1 --server.port 8512
```

### Docker Compose

Build the image and start the application.

```bash
docker compose build pipeline
docker compose up -d
```

Inspect execution.

```bash
docker compose ps -a
docker compose logs pipeline
```

The pipeline exits after publishing validated results. The dashboard remains available at `http://127.0.0.1:8512` on your local machine.

Stop the application.

```bash
docker compose down
```

The named Docker volume preserves generated results between container recreations.

Use one dashboard launch method at a time because native and containerised execution share port 8512.

</details>

<details>
<summary><strong>Explore pipeline architecture, checkpoints and failure recovery</strong></summary>

<br>

### Public pipeline architecture

```mermaid
flowchart TD
    A["Seven fictional CSV inputs"] --> B[("DuckDB")]
    B --> C["Outbound eligibility"]
    B --> D["Inbound routing"]
    B --> E["Customer assessment"]
    C --> F["Drafts and approvals"]
    D --> G["Local CRM tasks"]
    E --> G
    B -->|Positive replies| G
    F --> H["Validation"]
    G --> H
    H --> I["Review and CRM exports"]
    H --> J["Validated snapshot"]
    J --> K["Streamlit dashboard"]
```

A single process owns database writes. The dashboard reads the latest validated JSON snapshot and can remain open during pipeline execution.

### Execution commands

| Command | Purpose |
|---|---|
| `python main.py` | Execute the pipeline |
| `python main.py --status` | Inspect the latest published results |
| `python main.py --rebuild` | Recalculate all stages |
| `python main.py --resume` | Resume interrupted processing |
| `python main.py --interrupt-before 04_drafts` | Simulate a controlled interruption |

### Recovery demonstration

Introduce a controlled failure.

```bash
python main.py --interrupt-before 04_drafts
```

Resume processing.

```bash
python main.py --resume
```

Inspect the results.

```bash
python main.py --status
```

Completed stages are reused when the source inputs and processing fingerprint remain unchanged.

### Generated outputs

| File | Purpose |
|---|---|
| `runtime/flow.duckdb` | Persistent demonstration database |
| `runtime/review.csv` | Outreach review workspace |
| `runtime/crm.csv` | Simulated CRM tasks |
| `runtime/snapshot.json` | Validated dashboard snapshot |

Generated runtime files are excluded from version control.

</details>

<details>
<summary><strong>Compare the private engine and public implementation</strong></summary>

<br>

| Capability | Private engine | Public implementation |
|---|---|---|
| Orchestration | 29 stages | Six stages |
| Database | Integrated revenue database | Persistent local DuckDB |
| Data ingestion | Multiple operational sources | Synthetic CSV datasets |
| Identity resolution | Cross-source reconciliation | Domain-based reconciliation |
| Commercial research | Live integrations | Fictional evidence |
| Qualification | Proprietary decision models | Illustrative eligibility rules |
| Buyer intelligence | Research and prioritisation | Demonstration buyer selection |
| Outreach | Personalised multichannel sequences | Illustrative drafts |
| Inbound | Functional website and routing | Simulated submissions |
| Salesforce | API and Flow Builder | Local task simulation |
| Google Sheets | Operational review workspace | CSV review workspace |
| Customer intelligence | Expansion and retention | Reproducible scenarios |
| Analytics | Five dashboard pages | Five dashboard pages |
| Docker | Coordinated service environment | Docker Compose configuration |
| Testing | Integration and regression validation | Thirteen automated tests |

</details>

---

## Engineering challenges and production considerations

<details>
<summary><strong>Explore engineering challenges and design decisions</strong></summary>

<br>

| Engineering challenge | Design response |
|---|---|
| Fragmented commercial information | Shared account identities and centralised storage |
| Duplicate source records | Normalisation and identity reconciliation |
| Repeated research expenditure | Evidence reuse, caching and bounded requests |
| Inconsistent commercial assessments | Structured evidence and deterministic controls |
| Missing contact information | Alternative outreach channels |
| Duplicate CRM activity | Existing-record matching and reconciliation |
| Conflicting customer signals | Retention and intervention prioritisation |
| Interrupted processing | Transactional checkpoints and recovery |
| Concurrent analytical access | Coordinated writes and validated snapshots |
| Unintended outreach | Manual approval and suppression controls |
| Commercial confidentiality | Independent public implementation and synthetic data |

</details>

<details>
<summary><strong>Explore production deployment and scaling considerations</strong></summary>

<br>

RevenueFlow was developed and validated in a local environment. A production deployment would require additional infrastructure and operational controls appropriate to the organisation's workload.

| Area | Proposed production approach |
|---|---|
| Hosting | Managed containers or appropriately sized virtual machines |
| Database | Transactional storage where concurrent workloads require it |
| Authentication | Identity management and role-based access |
| Secrets | Managed credential storage and rotation |
| Scheduling | Automated execution and dependency management |
| Monitoring | Centralised logging, metrics and alerting |
| Reliability | Retries, checkpoints and operational recovery |
| Data protection | Encryption, retention policies and access controls |
| API expenditure | Quotas, caching and consumption monitoring |
| Deployment | Versioned images and controlled release pipelines |
| Disaster recovery | Automated backups and tested restoration |

DuckDB can remain an analytical processing component where appropriate. Higher-concurrency transactional workloads would require a separate operational database assessment.

The proposed cloud production architecture has not been deployed.

</details>

---

## Technical documentation

| Resource | Description |
|---|---|
| [System Architecture](docs/architecture.md) | Data model, execution order and processing responsibilities |
| [Validation Record](docs/validation.md) | Automated testing and validation scope |
| [Verification Guide](docs/verification.md) | Reproducible experiments and recovery scenarios |
| [Private Implementation Evidence](docs/screenshots/private-engine/) | Original implementation screenshots |
| [Public Demonstration Evidence](docs/screenshots/public-demo/) | Executable demonstration screenshots |

---

## About the project

I built RevenueFlow to demonstrate how commercial strategy, data engineering, CRM automation and software engineering can work together to improve revenue operations.

The project explores opportunities to improve qualification consistency, reduce duplicated work, identify customer risks earlier and coordinate commercial action across teams.

Quantifying financial impact would require sustained operational measurement against an established baseline.

**Areas of expertise demonstrated**

`GTM Engineering` · `Revenue Operations` · `Data Engineering` · `Solutions Engineering` · `Salesforce Automation` · `AI-Assisted Automation` · `Systems Integration` · `Customer Lifecycle Intelligence`

---

**RevenueFlow Engine** · SQL-Powered GTM & Revenue Intelligence

*Designed and developed by Frances Ehinor.*