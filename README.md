# Flask DevSecOps App

A small Flask web app with a 6-stage DevSecOps pipeline on GitHub Actions and AWS ECS Fargate infrastructure written in Terraform.

## Pipeline

| Stage | Tool | What it does |
|-------|------|--------------|
| 1. Build & test | flake8, pytest | Lint the code and run unit tests with coverage |
| 2. SAST & dependency scan | Bandit, Trivy FS | Find insecure Python code, vulnerable packages and leaked secrets |
| 3. CodeQL | GitHub CodeQL | Deep static analysis of the Python code |
| 4. IaC scan | Trivy config | Check the Terraform in `infra/` for misconfigurations |
| 5. Docker build | Buildx | Build the image, start it and check `/health` (smoke test) |
| 6. Container scan & SBOM | Trivy image | Scan the image for CVEs and generate a CycloneDX SBOM |

Stages 2, 3 and 4 run in parallel after stage 1. All scan results appear in the repo's **Security → Code scanning** tab, and the SBOM is downloadable from each run's **Artifacts**.

By default the Trivy scans only *report* findings. To make HIGH/CRITICAL findings fail the build, set `FAIL_ON_VULNS: "true"` in `.github/workflows/devsecops-pipeline.yml`. Bandit always fails the build on medium-or-higher issues.

> The repository must be **public** (or have GitHub Advanced Security) for CodeQL and the Security-tab uploads to work.

## Run locally

```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements-dev.txt

flask --app app.main run          # http://localhost:5000
python -m pytest tests/           # tests
flake8 .                          # lint
bandit -r app/ -ll                # security scan
```

## Run with Docker

```bash
docker build -t flask-devsecops-app .
docker run -p 5000:5000 flask-devsecops-app
```

## Infrastructure (optional, costs money on AWS)

`infra/` creates an ECR repository, an ECS Fargate cluster running 2 containers, an Application Load Balancer and CloudWatch logs.

```bash
cd infra
terraform init
terraform apply                    # creates ECR + cluster + ALB
# push an image to the ECR URL from the outputs, tagged e.g. with your commit SHA,
# then: terraform apply -var="image_tag=<that tag>"
terraform destroy                  # remove everything when done
```

## Project structure

```
app/                 Flask app (routes, config, template, CSS)
tests/               pytest tests
infra/               Terraform for AWS ECS Fargate
.github/workflows/   DevSecOps pipeline
Dockerfile           Multi-stage, non-root image with a health check
requirements.txt     Runtime dependencies
requirements-dev.txt Test, lint and scan tools
```
