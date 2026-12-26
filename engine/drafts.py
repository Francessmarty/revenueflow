"""Independent example copy. A draft is never an instruction to send."""
def channels(mailbox, status, profile):
    if mailbox and mailbox.strip() and status != "invalid":
        yield "Email", "Review" if status == "verified" else "Verify manually"
        if status == "verified":
            return
    if profile:
        yield "LinkedIn", "Review"


def generate(db):
    db.execute("""CREATE OR REPLACE TABLE serving.drafts(
        account VARCHAR, person VARCHAR, channel VARCHAR, gate VARCHAR,
        subject VARCHAR, initial VARCHAR, follow_up VARCHAR, closing VARCHAR,
        PRIMARY KEY(account,channel))""")
    targets = db.execute("""SELECT account, company, person, mailbox, verification,
                            profile, observation FROM decisions.outbound
                            WHERE disposition='Prepare drafts'""").fetchall()
    for account, company, person, mail, status, profile, signal in targets:
        for channel, gate in channels(mail, status, profile):
            question = "How are you tracking exceptions across sites?"
            if channel == "Email":
                intro = (f"Hello {person}, I read that {company} is {signal}. {question} "
                         "I can share a sample handover checklist for the operations team.")
            else:
                intro = f"Hi {person}, I saw that {company} is {signal}. {question}"
            db.execute("INSERT INTO serving.drafts VALUES (?,?,?,?,?,?,?,?)", [
                account, person, channel, gate,
                f"Operations at {company}" if channel == "Email" else "",
                intro, "Would a one-page example of a shift handover help?",
                "I'll close the loop here. Happy to share the example another time."])
    db.execute("""CREATE OR REPLACE TABLE serving.review AS
        SELECT d.*, CASE
        WHEN a.decision='rejected' AND d.channel=a.channel THEN 'Rejected'
        WHEN a.decision='approved' AND d.channel<>a.channel THEN 'Suppress alternative'
        WHEN d.gate='Verify manually' THEN 'Verify manually'
        WHEN a.decision='approved' THEN 'Approved in simulation'
        ELSE 'Pending review' END AS approval
        FROM serving.drafts d LEFT JOIN raw.approvals a ON d.account=a.domain""")
    if db.execute("""SELECT count(*) FROM (
        SELECT domain FROM raw.approvals GROUP BY domain HAVING count(*)>1
        UNION ALL SELECT a.domain FROM raw.approvals a LEFT JOIN serving.drafts d
        ON a.domain=d.account AND a.channel=d.channel
        WHERE d.account IS NULL OR a.decision IS NULL OR a.decision NOT IN ('approved','rejected')
        OR (a.decision='approved' AND d.gate='Verify manually'))""").fetchone()[0]:
        raise ValueError("Invalid or conflicting approval. Check samples/approvals.csv.")
