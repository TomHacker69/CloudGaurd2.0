from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "cloudguard_secret"

# ---------------- Dummy Findings Data ---------------- #

FINDINGS = [
    {
        "severity": "CRITICAL",
        "title": "S3 bucket publicly accessible",
        "resource": "prod-logs",
        "provider": "AWS",
        "status": "Open",
        "date": "Dec 14, 2024"
    },
    {
        "severity": "CRITICAL",
        "title": "IAM user without MFA enabled",
        "resource": "admin@company.com",
        "provider": "AWS",
        "status": "In Progress",
        "date": "Dec 13, 2024"
    },
    {
        "severity": "HIGH",
        "title": "Security group allows unrestricted SSH",
        "resource": "sg-01ab23",
        "provider": "AWS",
        "status": "Open",
        "date": "Dec 12, 2024"
    },
    {
        "severity": "CRITICAL",
        "title": "Public blob storage enabled",
        "resource": "prodstorage",
        "provider": "Azure",
        "status": "Open",
        "date": "Dec 11, 2024"
    },
    {
        "severity": "MEDIUM",
        "title": "Encryption disabled",
        "resource": "gcp-data-bucket",
        "provider": "GCP",
        "status": "Open",
        "date": "Dec 10, 2024"
    }
]

# ---------------- Utility Functions ---------------- #

def calculate_counts():
    counts = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
    for f in FINDINGS:
        counts[f["severity"]] += 1
    return counts

def calculate_security_score():
    score = 100
    for f in FINDINGS:
        if f["severity"] == "CRITICAL":
            score -= 5
        elif f["severity"] == "HIGH":
            score -= 3
        elif f["severity"] == "MEDIUM":
            score -= 2
    return max(score, 0)

# ---------------- Routes ---------------- #

@app.route("/")
def dashboard():
    counts = calculate_counts()
    score = calculate_security_score()

    provider_scores = {
        "AWS": 78,
        "Azure": 72,
        "GCP": 85
    }

    return render_template(
        "dashboard.html",
        counts=counts,
        score=score,
        provider_scores=provider_scores
    )

@app.route("/configure-scan", methods=["GET", "POST"])
def configure_scan():
    if request.method == "POST":
        session["providers"] = request.form.getlist("providers")
        session["scan_started"] = True
        return redirect(url_for("dashboard"))
    return render_template("configure_scan.html")

@app.route("/findings")
def findings():
    severity = request.args.get("severity")
    provider = request.args.get("provider")

    filtered = FINDINGS
    if severity:
        filtered = [f for f in filtered if f["severity"] == severity]
    if provider:
        filtered = [f for f in filtered if f["provider"] == provider]

    return render_template("findings.html", findings=filtered)

if __name__ == "__main__":
    app.run(debug=True)
 