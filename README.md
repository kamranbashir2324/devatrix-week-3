# Devatrix Week 3 – Build a CI Pipeline

## Project Overview

This project was developed as part of the Devatrix Technologies Engineering Fellowship Program (2026–27).

The objective is to build an automated Continuous Integration (CI) pipeline for a Python-based temperature conversion API using GitHub Actions, pytest, Flake8, Docker, and GitHub Container Registry (GHCR).

The pipeline automatically checks code quality, runs automated tests, builds a Docker image, and publishes the image to GHCR when changes are successfully pushed to the main branch.

## Technologies Used

- Linux (Ubuntu)
- Python 3.14
- Flask
- pytest
- Flake8
- Docker
- Git and GitHub
- GitHub Actions
- GitHub Container Registry (GHCR)
- YAML

## Project Structure

```text
devatrix-week-3/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── src/
│   ├── __init__.py
│   └── app.py
│
├── tests/
│   └── test_app.py
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── pytest.ini
├── requirements.txt
└── README.md
```

## API Features

The project includes a Flask API with the following endpoints:

### 1. Health Check

Endpoint:

`GET /health`

Checks whether the application is running.

Sample response:

```json
{
  "status": "healthy"
}
```

### 2. Temperature Conversion

Endpoint:

`GET /convert?celsius=25`

Converts Celsius temperature into Fahrenheit.

Sample response:

```json
{
  "celsius": 25.0,
  "fahrenheit": 77.0
}
```

### API Validation

- Supports normal temperature values.
- Supports negative temperature values.
- Returns HTTP 400 for invalid input.
- Returns HTTP 400 when the temperature parameter is missing.

## Local Setup and Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/kamranbashir2324/devatrix-week-3.git

cd devatrix-week-3
```

### Step 2: Create Virtual Environment

```bash
python3 -m venv venv

source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python src/app.py
```

The application runs on port `5001`.

### Step 5: Test API Endpoints

Health check:

```bash
curl http://localhost:5001/health
```

Temperature conversion:

```bash
curl "http://localhost:5001/convert?celsius=25"
```

Negative temperature:

```bash
curl "http://localhost:5001/convert?celsius=-40"
```

Invalid input:

```bash
curl "http://localhost:5001/convert?celsius=abc"
```

## Automated Testing

The project uses pytest to validate API functionality.

Run tests:

```bash
pytest -v
```

### Test Coverage

The project includes six automated tests:

1. Health endpoint test.
2. Normal temperature conversion test.
3. Freezing point conversion test.
4. Negative temperature conversion test.
5. Invalid temperature input test.
6. Missing temperature parameter test.

**Test Result:** 6 tests passed successfully.

### Code Quality Check

Flake8 is used to check Python code quality and formatting.

```bash
flake8 src tests
```

The lint check completed successfully without errors.

## Docker Containerization

The application is containerized using Docker.

### Build Docker Image

```bash
docker build -t devatrix-week-3:latest .
```

### Run Docker Container

```bash
docker run -d --name devatrix-api -p 5001:5001 devatrix-week-3:latest
```

### Test Containerized Application

```bash
curl http://localhost:5001/health
```

```bash
curl "http://localhost:5001/convert?celsius=25"
```

## GitHub Actions CI Pipeline

GitHub Actions automates the project's quality checks and Docker image publishing process.

The workflow is configured in:

`.github/workflows/ci.yml`

### Pipeline Stages

**1. Lint and Test**

- Installs Python dependencies.
- Runs Flake8 code quality checks.
- Executes pytest automated tests.

**2. Docker Image Build**

- Builds the application Docker image.
- Runs only after successful linting and testing.

**3. Publish to GHCR**

- Runs only after successful main branch checks.
- Authenticates using GitHub's built-in `GITHUB_TOKEN`.
- Publishes the Docker image to GitHub Container Registry.
- Uses the Git commit SHA as the image tag.
- Has package write permission only in the publish job.

### Workflow Triggers

The pipeline runs on:

- Pull requests targeting `main`.
- Pushes to the `main` branch.

Images are not published from pull requests.

## CI Failure and Recovery Demonstration

An intentional failing test was introduced on a separate branch to verify that GitHub Actions detects broken code.

The workflow correctly detected the failing test.

After fixing the issue, the pull request workflow passed successfully.

This demonstrated automated failure detection and recovery.

### CI Pipeline Run Evidence

**Failed CI Run:**

[View Failed GitHub Actions Workflow](https://github.com/kamranbashir2324/devatrix-week-3/actions/runs/49380328451)

**Latest Successful CI Run:**

[View Latest Successful GitHub Actions Workflow](https://github.com/kamranbashir2324/devatrix-week-3/actions/runs/49615109263)

The latest successful workflow completed all three jobs:

- Lint and Test
- Build Docker Image
- Publish to GHCR

## GitHub Container Registry (GHCR)

The Docker image is published to GitHub Container Registry.

**Image Name:**

`ghcr.io/kamranbashir2324/devatrix-week-3`

Images are tagged using the full Git commit SHA for traceability.

### Tested Published Image

The following commit-SHA image was pulled and tested successfully:

`10d9c017b80f55e4a5a63686331dd81b655f9f48`

### Pull Docker Image

```bash
sudo docker pull ghcr.io/kamranbashir2324/devatrix-week-3:10d9c017b80f55e4a5a63686331dd81b655f9f48
```

### Run Docker Container

```bash
sudo docker run -d --name devatrix-week3-smoke -p 5002:5001 ghcr.io/kamranbashir2324/devatrix-week-3:10d9c017b80f55e4a5a63686331dd81b655f9f48
```

### Smoke Test

Health check:

```bash
curl http://localhost:5002/health
```

Temperature conversion:

```bash
curl "http://localhost:5002/convert?celsius=25"
```

**Verified Results:**

- Health endpoint returned HTTP 200.
- Temperature conversion returned the expected Fahrenheit value.
- Docker container started successfully.

## Release Tag

The project includes the following Git release tag:

`v1.0.0`

## CI vs Continuous Delivery vs Continuous Deployment

### Continuous Integration (CI)

Continuous Integration automatically checks code changes through linting, automated testing, and build processes.

### Continuous Delivery

Continuous Delivery ensures that successfully validated application changes are ready for release, but production deployment requires manual approval.

### Continuous Deployment

Continuous Deployment automatically releases successfully validated changes to production without requiring manual approval.

**This project primarily demonstrates Continuous Integration and automated container image publishing. It does not implement automatic production deployment.**

## Screenshots and Project Evidence

### 1. GitHub Actions Pipeline Overview

![GitHub Actions Overview](./01-GitHub-Actions-Overview.png)

### 2. CI Failure Detection

![CI Failure Details](./02-CI-Failure-Details.png)

### 3. Successful Pull Request Workflow

![Successful PR Workflow](./03-Successful-PR-Workflow.png)

### 4. GitHub Container Registry Package

![GHCR Docker Package](./04-GHCR-Docker-Package.png)

### 5. Docker Image Smoke Test

![Docker Smoke Test](./05-Docker-Smoke-Test.png)

### 6. GitHub Repository Overview

![GitHub Repository Overview](./06-GitHub-Repository-Overview.png)

## Known Limitations

- This is a demonstration project, not a production-ready application.
- The API does not include authentication.
- No database is required for temperature conversion.
- The pipeline builds and publishes Docker images but does not automatically deploy them to production.
- The application uses a simple Flask development server.

## Learning Outcomes

Through this project, I gained practical experience in:

- Creating automated CI pipelines using GitHub Actions.
- Writing and executing Python tests using pytest.
- Performing code quality checks using Flake8.
- Building Docker images.
- Publishing versioned Docker images to GHCR.
- Managing Git branches and pull requests.
- Detecting and fixing CI pipeline failures.
- Understanding Continuous Integration, Continuous Delivery, and Continuous Deployment.

## Repository

GitHub Repository:

[https://github.com/kamranbashir2324/devatrix-week-3](https://github.com/kamranbashir2324/devatrix-week-3)

---

**DEVATRIX TECHNOLOGIES | ENGINEERING FELLOWSHIP PROGRAM 2026–27**

**Week 3: Build a CI Pipeline**

Built as a hands-on DevOps engineering project.
