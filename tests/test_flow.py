import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import duckdb

from engine.runner import ROOT, run
from engine.drafts import channels


class Flow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.home = Path(cls.tmp.name)
        cls.counts = run(home=cls.home)
        cls.data = json.loads((cls.home/"snapshot.json").read_text())

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_counts(self):
        self.assertEqual(self.counts, dict(accounts=14,outbound=14,inbound=5,customers=6,
                                          activity=3,drafts=4,tasks=11))

    def test_normalisation(self):
        self.assertEqual(sum(x["source_rows"]==2 for x in self.data["accounts"]),1)

    def test_channels(self):
        self.assertEqual(list(channels("x","unknown","p")), [("Email","Verify manually"),("LinkedIn","Review")])
        self.assertEqual(list(channels(None,None,"p")), [("LinkedIn","Review")])
        self.assertEqual(list(channels("x","invalid",None)), [])
        self.assertEqual(list(channels("x","verified","p")), [("Email","Review")])

    def test_suppression_and_copy(self):
        drafts = self.data["drafts"]
        self.assertEqual(set(x["account"] for x in drafts),{"bayline.example","parcel.example","ferry.example"})
        self.assertTrue(all(x["initial"] and x["follow_up"] and x["closing"] for x in drafts))
        self.assertTrue(all(x["person"]!="Kai" for x in drafts))

    def test_retention_before_expansion(self):
        lumen = next(x for x in self.data["customers"] if x["domain"]=="lumen.example")
        self.assertEqual((lumen["utilisation"],lumen["lane"]),(100,"Retention"))
        self.assertEqual(sum(x["lane"]=="Expansion" for x in self.data["customers"]),2)

    def test_routing(self):
        self.assertEqual({r["owner"] for r in self.data["inbound"]},
                         {"Sales review","Support","Account management","Partnerships","Human triage"})

    def test_response_once(self):
        self.assertEqual([r["task_id"] for r in self.data["tasks"] if r["lane"]=="Outbound"],
                         ["response/peak.example"])

    def test_resume(self):
        home = self.home/"recovery"
        with self.assertRaises(RuntimeError):
            run(home=home,stop_before="04_drafts")
        self.assertFalse((home/"snapshot.json").exists())
        self.assertEqual(run(home=home,resume=True),self.counts)
        with duckdb.connect(str(home/"flow.duckdb")) as db:
            self.assertEqual(db.execute("SELECT count(*) FROM ops.history WHERE result='pass'").fetchone()[0],6)

    def test_incremental(self):
        home = self.home/"incremental"
        run(home=home)
        before = (home/"snapshot.json").read_bytes()
        run(home=home)
        with duckdb.connect(str(home/"flow.duckdb")) as db:
            self.assertEqual(db.execute("SELECT count(*) FROM ops.history").fetchone()[0],6)
        run(home=home,rebuild=True)
        self.assertEqual(before,(home/"snapshot.json").read_bytes())

    def test_conflict_does_not_publish(self):
        home = self.home/"conflict"
        inputs = shutil.copytree(ROOT/"samples",home/"samples")
        run(inputs,home)
        before = (home/"snapshot.json").read_bytes()
        with (inputs/"activity.csv").open("a") as f:
            f.write("A01,finch.example,positive_reply\n")
        with self.assertRaises(ValueError):
            run(inputs,home)
        self.assertEqual((home/"snapshot.json").read_bytes(),before)

    def test_pages(self):
        from streamlit.testing.v1 import AppTest
        import engine.runner
        with patch.object(engine.runner,"HOME",self.home):
            app = AppTest.from_file(str(ROOT/"dashboard.py"),default_timeout=25).run()
            for name in ("Data quality","Outbound","Inbound","Expansion","Retention"):
                app.radio[0].set_value(name).run()
                self.assertFalse(app.exception)
                self.assertTrue(app.metric)

    def test_alternative_channel(self):
        home = self.home/"approval"
        inputs = shutil.copytree(ROOT/"samples",home/"samples")
        approvals = inputs/"approvals.csv"
        approvals.write_text("domain,channel,decision\nparcel.example,LinkedIn,approved\n")
        run(inputs,home)
        rows = json.loads((home/"snapshot.json").read_text())["drafts"]
        self.assertEqual({x["channel"]:x["approval"] for x in rows if x["person"]=="Sol"},
                         {"Email":"Suppress alternative","LinkedIn":"Approved in simulation"})

    def test_unverified_approval_blocked(self):
        home = self.home/"blocked"
        inputs = shutil.copytree(ROOT/"samples",home/"samples")
        (inputs/"approvals.csv").write_text("domain,channel,decision\nparcel.example,Email,approved\n")
        with self.assertRaises(ValueError):
            run(inputs,home)
