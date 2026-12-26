"""Read only the last validated snapshot. No concurrent database connection."""
import json
from collections import Counter
import streamlit as st
from engine.runner import HOME

st.set_page_config(page_title="RevenueFlow | Decision desk", page_icon="↗", layout="wide")
st.markdown("""<style>
.block-container{padding-top:3.6rem;max-width:1280px}
[data-testid="stMetric"]{background:white;border:1px solid #dbe6ec;border-radius:14px;padding:16px}
[data-testid="stMetricValue"]{color:#08675e;font-weight:650}
h1,h2,h3{letter-spacing:-.03em}
</style>""", unsafe_allow_html=True)
path = HOME / "snapshot.json"
if not path.exists():
    st.info("Run python main.py and refresh this page.")
    st.stop()
data = json.loads(path.read_text())
pages = ["Data quality", "Outbound", "Inbound", "Expansion", "Retention"]
with st.sidebar:
    st.title("↗ RevenueFlow")
    st.caption("REVENUE INTELLIGENCE")
    page = st.radio("Workspace", pages)
    st.divider()
    st.markdown("**Synthetic data**")
    st.caption("Local simulation · No live integrations")
    st.code(data["revision"][:12])
    st.button("Refresh snapshot")
st.caption("OPERATIONS   /   " + page.upper())
st.title(page)
a, d, i, c, t = [data[key] for key in ("accounts","drafts","inbound","customers","tasks")]
raw = data["raw_counts"]


def metrics(*pairs):
    for col, (name, value) in zip(st.columns(len(pairs)), pairs):
        col.metric(name, value)


def table(rows, columns):
    if rows:
        st.dataframe([{key.replace("_"," ").title(): row[key] for key in columns.split()} for row in rows],
                     hide_index=True, width="stretch")
    else:
        st.info("No records match this selection.")


if page == pages[0]:
    st.write("Which records survived reconciliation?")
    metrics(("Source accounts",raw["accounts"]),("Distinct accounts",len(a)),
            ("Duplicate accounts",raw["accounts"]-len(a)),("CRM tasks",len(t)))
    st.subheader("Source reconciliation")
    rows = [{"source":k.title(),"input":raw[k],"kept":len(data[k]),"duplicates":raw[k]-len(data[k])}
            for k in ("accounts","inbound","activity")]
    table(rows,"source input kept duplicates")
    st.subheader("Account directory")
    region = st.selectbox("Region", ["All"]+sorted({r["region"] for r in a}))
    table([x for x in a if region in ("All",x["region"])],"company account sector region source_rows")
    with st.expander("Inspect simulated CRM tasks"):
        table(t,"task_id domain lane action")
elif page == pages[1]:
    st.write("Who can we contact, and which accounts should we leave alone?")
    metrics(("Recipients",len({x["account"] for x in d})),("Email drafts",sum(x["channel"]=="Email" for x in d)),
            ("LinkedIn drafts",sum(x["channel"]=="LinkedIn" for x in d)),("Manual email checks",sum(x["gate"]=="Verify manually" for x in d)))
    st.subheader("Review queue")
    st.caption("Each row is a sequence. Alternative channels for the same buyer are mutually exclusive. No messages are sent.")
    table(d,"account person channel gate approval")
    if d:
        r = st.selectbox("Preview sequence", d, format_func=lambda x:x["account"]+" · "+x["channel"])
        with st.container(border=True):
            st.markdown("**"+(r["subject"] or "LinkedIn introduction")+"**")
            st.write(r["initial"])
            st.caption("FOLLOW-UP  /  "+r["follow_up"])
            st.caption("CLOSING  /  "+r["closing"])
    st.subheader("Eligibility and evidence")
    table(data["outbound"],"company disposition observation role")
elif page == pages[2]:
    st.write("Where should each request go?")
    metrics(("Received",raw["inbound"]),("Unique cases",len(i)),("Duplicates",raw["inbound"]-len(i)),
            ("Human triage",sum(x["owner"]=="Human triage" for x in i)))
    owner = st.selectbox("Route",["All"]+sorted(set(x["owner"] for x in i)))
    table([x for x in i if owner in ("All",x["owner"])],"ticket company request owner")
    st.caption("Each unique ticket produces one local task. No opportunities are opened.")
else:
    expansion = page == pages[3]
    st.write("Which customers have reached capacity?" if expansion else "Which customer issue should we resolve first?")
    focus = [x for x in c if x["lane"]==page]
    full = [x for x in c if x["used"]>=x["seats"]]
    if expansion:
        metrics(("Customers",len(c)),("At capacity",len(full)),("Expansion reviews",len(focus)),
                ("Deferred for risk",len(full)-len(focus)))
        table(full,"company seats used utilisation lane action")
        st.caption("Utilisation is a percentage. Capacity signals are leads for review, not booked revenue.")
    else:
        metrics(("Retention reviews",len(focus)),("Urgent cases",sum(x["urgent_cases"] for x in c)),
                ("Overdue invoices",sum(x["invoice"]=="overdue" for x in c)))
        table(focus,"company urgent_cases renewal_days invoice action")
    st.subheader("Portfolio by next action")
    for lane, count in sorted(Counter(x["lane"] for x in c).items()):
        st.progress(count / len(c), text=f"{lane} · {count} of {len(c)}")
