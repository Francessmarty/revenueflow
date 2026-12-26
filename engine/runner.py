"""Single writer, transactional stage checkpoints and immutable dashboard snapshots."""
import hashlib
import json
import os
import time
from pathlib import Path

import duckdb
from engine.drafts import generate

ROOT = Path(__file__).resolve().parents[1]
HOME = Path(os.getenv("RF_DEMO_HOME", ROOT / "runtime"))
FILES = ("accounts", "signals", "people", "customers", "inbound", "activity", "approvals")
STAGES = ("01_ingest", "02_outbound", "03_lifecycle", "04_drafts", "05_crm", "06_validate")
VIEWS = dict(accounts="core.accounts", outbound="decisions.outbound",
             inbound="decisions.inbound", customers="decisions.customers",
             activity="core.activity", drafts="serving.review", tasks="serving.tasks")


def fingerprint(inputs):
    digest = hashlib.sha256()
    for file in ([inputs / f"{name}.csv" for name in FILES] +
                 sorted((ROOT / "sql").glob("*.sql")) + sorted((ROOT / "engine").glob("*.py"))):
        digest.update(file.name.encode() + b"\0" + file.read_bytes())
    return digest.hexdigest()


def audit(db):
    checks = {
        "customer suppression": "SELECT count(*) FROM serving.drafts d JOIN raw.customers c ON d.account=c.domain",
        "opt-out": "SELECT count(*) FROM serving.drafts d JOIN raw.people p ON d.account=p.domain WHERE opt_out='yes'",
        "empty draft": "SELECT count(*) FROM serving.drafts WHERE nullif(trim(initial),'') IS NULL",
        "inbound coverage": "SELECT abs((SELECT count(*) FROM core.inbound)-(SELECT count(*) FROM serving.tasks WHERE lane='Inbound'))",
        "conflicting activity": "SELECT count(*)-count(DISTINCT event_id) FROM core.activity",
        "retention priority": "SELECT count(*) FROM decisions.customers WHERE risk IS NOT NULL AND lane='Expansion'",
        "unmatched customer": "SELECT abs((SELECT count(*) FROM raw.customers)-(SELECT count(*) FROM decisions.customers))",
        "capacity": "SELECT count(*) FROM raw.customers WHERE seats IS NULL OR seats<=0 OR used<0",
    }
    for label, sql in checks.items():
        if db.execute(sql).fetchone()[0]:
            raise ValueError(f"Failed check: {label}")


def step(db, name, inputs):
    if name == "04_drafts":
        return generate(db)
    if name == "06_validate":
        return audit(db)
    if name == "01_ingest":
        for table in FILES:
            db.execute(f"CREATE OR REPLACE TABLE raw.{table} AS SELECT * FROM read_csv(?, header=true, all_varchar=true)",
                       [str(inputs / f"{table}.csv")])
        for col in ("seats", "used", "urgent_cases", "renewal_days"):
            db.execute(f"ALTER TABLE raw.customers ALTER {col} TYPE INTEGER")
    db.execute((ROOT / "sql" / f"{name}.sql").read_text())


def publish(db, home, key):
    snap = {"revision": key, "raw_counts": {}}
    for table in FILES:
        snap["raw_counts"][table] = db.execute(f"SELECT count(*) FROM raw.{table}").fetchone()[0]
    for name, view in VIEWS.items():
        result = db.execute(f"SELECT * FROM {view} ORDER BY ALL")
        fields = [col[0] for col in result.description]
        snap[name] = [dict(zip(fields, row)) for row in result.fetchall()]
    for view, path in (("serving.review", "review"), ("serving.tasks", "crm")):
        temp = home / f"{path}.tmp"
        db.execute(f"COPY (SELECT * FROM {view} ORDER BY ALL) TO ? (FORMAT CSV, HEADER)", [str(temp)])
        temp.replace(home / f"{path}.csv")
    tmp = home / "snapshot.tmp"
    tmp.write_text(json.dumps(snap, indent=2))
    tmp.replace(home / "snapshot.json")
    return {name: len(snap[name]) for name in VIEWS}


def run(inputs=ROOT / "samples", home=HOME, *, resume=False, rebuild=False, stop_before=None):
    home.mkdir(exist_ok=True, parents=True)
    key = fingerprint(inputs)
    with duckdb.connect(str(home / "flow.duckdb")) as db:
        for schema in ("raw", "core", "decisions", "serving", "ops"):
            db.execute(f"CREATE SCHEMA IF NOT EXISTS {schema}")
        db.execute("""CREATE TABLE IF NOT EXISTS ops.progress(revision VARCHAR, stage VARCHAR PRIMARY KEY);
                      CREATE TABLE IF NOT EXISTS ops.history(at_time TIMESTAMP DEFAULT current_timestamp,
                      revision VARCHAR, stage VARCHAR, result VARCHAR, ms DOUBLE)""")
        rows = db.execute("SELECT revision, stage FROM ops.progress").fetchall()
        done = {stage for rev, stage in rows if rev == key}
        if resume and rows and len(done) != len(rows):
            raise ValueError("Inputs or code changed. Run python main.py for a fresh pass.")
        if rebuild or not done or (not resume and len(done) != len(STAGES)):
            db.execute("DELETE FROM ops.progress")
            done.clear()
        for name in STAGES:
            if name in done:
                print("REUSE", name)
                continue
            start = time.perf_counter()
            db.execute("BEGIN")
            try:
                if name == stop_before:
                    raise RuntimeError("Controlled interruption for recovery exercise")
                step(db, name, inputs)
                db.execute("INSERT INTO ops.progress VALUES (?,?)", [key, name])
                elapsed = round(1000*(time.perf_counter()-start), 2)
                db.execute("INSERT INTO ops.history VALUES (default,?,?,'pass',?)", [key,name,elapsed])
                db.execute("COMMIT")
                print("PASS ", name, elapsed, "ms")
            except Exception:
                db.execute("ROLLBACK")
                db.execute("INSERT INTO ops.history VALUES (default,?,?,'failed',NULL)", [key,name])
                raise
        if fingerprint(inputs) != key:
            db.execute("DELETE FROM ops.progress")
            raise ValueError("Inputs changed during run. Run again.")
        audit(db)
        counts = publish(db, home, key)
        print("Validated", counts)
        print("Local simulation only. No messages sent.")
        return counts
