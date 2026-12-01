# CI/CD Tools and Practices Final Project

![Build Status](../../actions/workflows/workflow.yml/badge.svg)

**Project name:** Counter Service CI/CD Pipeline

This repository contains the final project for the **CI/CD Tools and Practices** course.
It is a small Python Flask microservice (a hit counter) that is automatically linted,
tested, built and deployed using a complete CI/CD pipeline.

## What's inside

| Path | Purpose |
|------|---------|
| `service/` | Flask counter microservice (REST API) |
| `tests/` | Unit tests run with `nose` |
| `.github/workflows/workflow.yml` | GitHub Actions CI: lint with flake8 + unit tests with nose |
| `.tekton/tasks.yml` | Tekton tasks: `cleanup` and `nose` |
| `.tekton/pipeline.yml` | Tekton/OpenShift pipeline: cleanup → clone → lint → test → build → deploy |
| `.tekton/pvc.yml` | PersistentVolumeClaim used as the pipeline workspace |
| `Dockerfile` | Container image for OpenShift |

## REST API

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Service info |
| GET | `/health` | Health check |
| GET | `/counters` | List all counters |
| POST | `/counters/<name>` | Create a counter |
| GET | `/counters/<name>` | Read a counter |
| PUT | `/counters/<name>` | Increment a counter |
| DELETE | `/counters/<name>` | Delete a counter |

## Run locally

```bash
pip install -r requirements.txt
flake8 service --count --max-complexity=10 --max-line-length=127 --statistics
nosetests -v --with-spec --spec-color
gunicorn --bind=0.0.0.0:8080 --log-level=info service:app
```

## CI/CD

- **CI (GitHub Actions):** every push / pull request to `main` installs dependencies,
  lints with flake8, and runs unit tests with nose.
- **CD (Tekton / OpenShift Pipelines):** cleanup → git-clone → flake8 → nose →
  buildah (build image) → openshift-client (deploy).

## License

Licensed under the Apache License 2.0.
