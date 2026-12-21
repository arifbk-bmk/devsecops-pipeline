from flask import Flask

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Arif | DevSecOps Project</title>
  <style>
    body { font-family: Arial, sans-serif; background: #0f172a; color: #e2e8f0; text-align: center; padding: 60px 20px; }
    h1 { color: #38bdf8; }
    .step { display: inline-block; background: #1e293b; border: 1px solid #334155; border-radius: 8px; padding: 10px 16px; margin: 6px; }
    a { color: #38bdf8; }
  </style>
</head>
<body>
  <h1>Hello from my DevSecOps pipeline!</h1>
  <p>Built by Arif. Every change is tested and scanned before release.</p>
  <div>
    <span class="step">Pytest</span>
    <span class="step">Semgrep</span>
    <span class="step">Trivy</span>
    <span class="step">Syft + Grype</span>
    <span class="step">GHCR</span>
    <span class="step">AWS EC2</span>
  </div>
  <p><a href="https://github.com/arifbk-bmk/devsecops-pipeline">View code on GitHub</a></p>
</body>
</html>
"""

@app.route('/')
def home():
    return PAGE