# Devatrix Week 3 – Build a CI Pipeline

## Project Overview

This project was developed as part of the **Devatrix Technologies Engineering Fellowship Program (2026–27)**.

The objective is to build an automated Continuous Integration (CI) pipeline for a Python Flask temperature-conversion API using GitHub Actions, Pytest, Flake8, Docker, and GitHub Container Registry (GHCR).

The pipeline automatically checks code quality, runs tests, builds a Docker image, and publishes the image to GHCR when changes are successfully pushed to the `main` branch.

## Technologies Used

- Python 3.14
- Flask
- Pytest
- Flake8
- Docker
- Git & GitHub
- GitHub Actions
- GitHub Container Registry (GHCR)
- Linux (Ubuntu)

## Project Features

- Python Flask temperature-conversion API.
- Health check endpoint.
- Celsius to Fahrenheit conversion.
- Automated testing using Pytest.
- Code quality checks using Flake8.
- Docker image creation.
- Automated CI pipeline using GitHub Actions.
- Docker image publishing to GHCR.
- Commit-SHA-based image tagging.
- CI failure detection and successful recovery demonstration.

## API Endpoints

| Endpoint | Description |
|---|---|
| `/health` | Checks API health status |
| `/convert?celsius=25` | Converts Celsius into Fahrenheit |

### Sample API Responses

**Health Check**

```json
{
  "status": "healthy"
}
```

**Temperature Conversion**

Request:

```text
/convert?celsius=25
```

Response:

```json
{
  "celsius": 25.0,
  "fahrenheit": 77.0
}
```

**Negative Temperature**

Request:

```text
/convert?celsius=-40
```

Response:

```json
{
  "celsius": -40.0,
  "fahrenheit": -40.0
}
```

**Invalid Input**

Invalid or missing temperature values return HTTP 400 with an error response.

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

## Local Setup and Installation

**1. Clone the repository**

```bash
git clone https://github.com/kamranbashir2324/devatrix-week-3.git
```

**2. Enter the project directory**

```bash
cd devatrix-week-3
```

**3. Create a virtual environment**

```bash
python3 -m venv venv
```

**4. Activate the virtual environment**

```bash
source venv/bin/activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Start the API**

```bash
python src/app.py
```

The API runs on port `5001`.

## Testing and Code Quality

Run the automated tests:

```bash
pytest -v
```

Run the lint check:

```bash
flake8 src tests
```

The project includes six test cases covering:

1. API health check.
2. Normal temperature conversion.
3. Freezing point conversion.
4. Negative temperature conversion.
5. Invalid temperature input.
6. Missing temperature input.

**Test Result:** All 6 tests passed successfully, and Flake8 reported no lint errors.

## Docker Usage

**Build the Docker image locally:**

```bash
docker build -t devatrix-week-3:latest .
```

**Run the container:**

```bash
docker run -d --name devatrix-week-3 -p 5001:5001 devatrix-week-3:latest
```

**Check API health:**

```bash
curl http://localhost:5001/health
```

**Test temperature conversion:**

```bash
curl "http://localhost:5001/convert?celsius=25"
```

## GitHub Actions – CI Pipeline

The project uses GitHub Actions to automate the CI process.

The workflow is triggered by:

- Push events to the `main` branch.
- Pull requests targeting the `main` branch.

### Pipeline Stages

**1. Lint and Test**

- Checks out the repository.
- Sets up Python.
- Installs project dependencies.
- Runs Flake8.
- Executes Pytest test cases.

**2. Docker Build**

- Builds the Docker image.
- Runs only after the testing job succeeds.

**3. Publish to GHCR**

- Runs only after successful checks on pushes to `main`.
- Authenticates using GitHub's `GITHUB_TOKEN`.
- Publishes the Docker image to GitHub Container Registry.
- Uses the Git commit SHA as the image tag.

The publish job has package write permission, while the other jobs use read-only repository permissions. Pull requests do not publish Docker images.

### CI Failure Demonstration

An intentional failing test was introduced on a separate branch to demonstrate that the CI pipeline detects broken changes.

The workflow failed as expected. After fixing the test, the pull request workflow passed successfully.

## GitHub Container Registry (GHCR)

The Docker image is published to:

```text
ghcr.io/kamranbashir2324/devatrix-week-3
```

Images are tagged using their Git commit SHA to provide traceability between source code and published container images.

### Pull the Latest Published Image

```bash
sudo docker pull ghcr.io/kamranbashir2324/devatrix-week-3:10d9c017b80f55e4a5a63686331dd81b655f9f48
```

### Run the Published Image

```bash
sudo docker run -d --name devatrix-week3-smoke -p 5002:5001 ghcr.io/kamranbashir2324/devatrix-week-3:10d9c017b80f55e4a5a63686331dd81b655f9f48
```

### Smoke Test

```bash
curl http://localhost:5002/health
```

```bash
curl "http://localhost:5002/convert?celsius=25"
```

Both endpoints were successfully tested using the published GHCR image.

### Release

Release tag:

```text
v1.0.0
```

## CI vs Continuous Delivery vs Continuous Deployment

**Continuous Integration (CI):**

Automatically integrates code changes and runs tests and quality checks to identify problems early.

**Continuous Delivery:**

Keeps successfully tested software ready for release, with deployment generally requiring manual approval.

**Continuous Deployment:**

Automatically deploys every change that successfully passes the required pipeline checks.

This project implements automated CI and Docker image publishing to GHCR. It does not implement automatic deployment to a production environment.

## Known Limitations

- The API supports Celsius-to-Fahrenheit conversion only.
- The application is designed as a small learning project.
- The pipeline publishes container images but does not deploy them to production.
- The API does not include authentication or a database.

## Learning Outcomes

Through this project, I gained practical experience in:

- Building and testing a Python Flask API.
- Writing automated tests using Pytest.
- Performing code quality checks using Flake8.
- Creating Docker images and containers.
- Configuring GitHub Actions workflows.
- Automating CI pipeline stages.
- Publishing Docker images to GHCR.
- Using commit SHA tags for image traceability.
- Identifying and fixing CI pipeline failures.

## Project Evidence and Screenshots

### 1. GitHub Actions Overview

![GitHub Actions Overview](./01-GitHub-Actions-Overview.png)

### 2. CI Failure Details

![CI Failure Details](./02-CI-Failure-Details.png)

### 3. Successful Pull Request Workflow

![Successful PR Workflow](./03-Successful-PR-Workflow.png)

### 4. GHCR Docker Package

![GHCR Docker Package](./04-GHCR-Docker-Package.png)

### 5. Docker Smoke Test

![Docker Smoke Test](./05-Docker-Smoke-Test.png)

### 6. GitHub Repository Overview

![GitHub Repository Overview](./06-GitHub-Repository-Overview.png)

## Repository and Package Links

**GitHub Repository:**  
https://github.com/kamranbashir2324/devatrix-week-3

**GitHub Actions:**  
https://github.com/kamranbashir2324/devatrix-week-3/actions

**GitHub Packages:**  
https://github.com/kamranbashir2324?tab=packages

---

**Developed as part of the Devatrix Technologies Engineering Fellowship Program (2026–27).**

*Built as a hands-on DevOps engineering project.*
