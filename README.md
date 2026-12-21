# DevSecOps Pipeline with AWS Deployment

A Flask app with a GitHub Actions CI pipeline that tests and security-scans the code, publishes a Docker image to GHCR, and runs on AWS EC2.

## Pipeline steps
1. Unit tests (pytest)
2. Code scan (Semgrep)
3. Docker build
4. Image scan (Trivy)
5. SBOM (Syft)
6. Dependency scan (Grype)
7. Publish image to GHCR
8.8. Auto-deploy to AWS EC2 over SSH

![Pipeline run](screenshots/pipeline.png)

## Security gate demo
Adding an old library (requests 2.19.1) failed the pipeline and blocked the merge.

![Failed run](screenshots/red.png)
![Passing run](screenshots/green.png)

## Live app
![App on EC2](screenshots/live.png)

## Tools
Python, Flask, GitHub Actions, Semgrep, Docker, Trivy, Syft, Grype, GHCR, AWS EC2