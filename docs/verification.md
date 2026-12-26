# Reviewer's walkthrough

Use fictional inputs only. Restore the supplied samples after each experiment before running the baseline tests. Run from the project root.

## 1. Reconcile repeated inputs

Run `python main.py` twice. The second run reports REUSE for all six stages. Run `python main.py --rebuild` to repeat all calculations. Check the results with Python.

```python
import duckdb
with duckdb.connect("runtime/flow.duckdb", read_only=True) as db:
    print(db.sql("SELECT stage, result, ms FROM ops.history ORDER BY at_time"))
    print(db.sql("SELECT lane, count(*) FROM serving.tasks GROUP BY lane"))
    print(db.sql("SELECT account, channel, approval FROM serving.review"))
```

The activity log contains two copies of A02. One positive response produces one follow-up task. The repeat run does not append tasks. History grows on a forced recalculation.

## 2. Approve one route

Append this line to samples/approvals.csv and run `python main.py`.

```csv
parcel.example,LinkedIn,approved
```

Find Parcel Studio in runtime/review.csv. LinkedIn is approved in simulation and email is suppressed. Change LinkedIn to Email on the same line. The engine should reject that approval because the mailbox is unverified. The last published dashboard remains available. Remove the added line and run again.

## 3. Recover from interruption

```bash
python main.py --interrupt-before 04_drafts
```

Expect a nonzero exit and a controlled interruption. Then run the following separately.

```bash
python main.py --resume
python main.py --status
```

The first three stages should show REUSE. The last three complete. Status always describes the last published snapshot. Inspect ops.history for failed attempts.

## 4. Change the customer decision

For lumen.example in samples/customers.csv, set urgent_cases to 0 and renewal_days to 45. Run the engine again and refresh Streamlit. Lumen moves to expansion while staying excluded from prospecting. Restore 2 and 10 and rerun.
