# Devatrix Week 3 – Automated CI Pipeline

## Project Overview

This project demonstrates an automated Continuous Integration (CI) pipeline using Python, Flask, pytest, flake8, Docker, GitHub Actions, and GitHub Container Registry (GHCR).

The pipeline automatically checks code quality, runs automated tests, builds a Docker image, and publishes the image to GHCR when changes are successfully pushed to the `main` branch.

## Technologies Used

- Python 3.14
- Flask
- pytest
- flake8
- Docker
- Git and GitHub
- GitHub Actions
- GitHub Container Registry (GHCR)

## Project Structure

```text
devatrix-week-3/
├── .github/
│   └── workflows/
│       └── ci.yml
├── src/
│   ├── __init__.py
│   └── app.py
├── tests/
│   └── test_app.py
├── .dockerignore
├── .gitignore
├── Dockerfile
├── pytest.ini
├── requirements.txt
└── README.md
```

## API Features

The project provides a simple temperature conversion API.

| Endpoint | Description |
|---|---|
| `/health` | Checks API health |
| `/convert?celsius=25` | Converts Celsius to Fahrenheit |

### Sample API Responses

Health check:

```json
{"status": "healthy"}
```

Temperature conversion:

```json
{
  "celsius": 25.0,
  "fahrenheit": 77.0
}
```

Invalid input returns HTTP 400.

## Local Setup

Clone the repository:

```bash
git clone https://github.com/kamranbashir2324/devatrix-week-3.git
cd devatrix-week-3
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the API:

```bash
python src/app.py
```

The API runs on:

`http://localhost:5001`

## Run Automated Tests

```bash
pytest -v
```

Run code quality checks:

```bash
flake8 src tests
```

### Test Coverage

Six automated tests cover:

- API health check
- Normal temperature conversion
- Freezing point conversion
- Negative temperature conversion
- Invalid input handling
- Missing input handling

Latest local test result: **6 passed**.

## Docker Usage

Build the Docker image:

```bash
docker build -t devatrix-week-3 .
```

Run the container:

```bash
docker run -d -p 5001:5001 --name devatrix-api devatrix-week-3
```

Test the API:

```bash
curl http://localhost:5001/health
```

```bash
curl "http://localhost:5001/convert?celsius=25"
```

## GitHub Actions CI Pipeline

The GitHub Actions workflow automatically runs on:

- Pushes to the `main` branch.
- Pull requests targeting the `main` branch.

### Pipeline Stages

1. **Lint:** Checks Python code quality using flake8.
2. **Test:** Runs automated tests using pytest.
3. **Docker Build:** Builds the Docker image.
4. **Publish:** Publishes the image to GHCR after successful main-branch checks.

The publish job uses restricted package-write permissions and does not publish images for pull requests.

## Failed and Successful CI Demonstration

An intentional failing test was introduced on a separate branch to demonstrate CI failure detection.

After correcting the test, the pull request workflow passed successfully.

Evidence:

- Failed workflow: Available in GitHub Actions history.
- Successful workflow: Available in the same pull request checks.

## Published Docker Image

Registry: GitHub Container Registry (GHCR)

Image:

```text
ghcr.io/kamranbashir2324/devatrix-week-3
```

Release tag:

```text
v1.0.0
```

Initial commit-SHA image tag:

```text
31036ee2f2581150074f3bbf47dedf7404fa4034
```

Pull the published image:

```bash
docker pull ghcr.io/kamranbashir2324/devatrix-week-3:31036ee2f2581150074f3bbf47dedf7404fa4034
```

Run the published image:

```bash
docker run -d -p 5001:5001 ghcr.io/kamranbashir2324/devatrix-week-3:31036ee2f2581150074f3bbf47dedf7404fa4034
```

## CI vs Continuous Delivery vs Continuous Deployment

- **Continuous Integration (CI):** Automatically checks code changes through linting and testing.
- **Continuous Delivery:** Keeps successfully built software ready for release.
- **Continuous Deployment:** Automatically releases every successful change to production.

This project implements CI and automated container publishing. It does not implement automatic production deployment.

## Known Limitations

- The API performs basic Celsius-to-Fahrenheit conversion only.
- No database or persistent storage is required.
- The project is designed for learning and CI pipeline demonstration.
- Production deployment and authentication are outside the project scope.

## Learning Outcomes

- Built a Python Flask API.
- Implemented automated tests with pytest.
- Applied code quality checks using flake8.
- Created a Docker image.
- Automated CI using GitHub Actions.
- Published a versioned, traceable container image to GHCR.
- Demonstrated failure detection and successful CI recovery.

## Repository

GitHub: https://github.com/kamranbashir2324/devatrix-week-3

---

**Devatrix Technologies Engineering Fellowship Program (2026–27)**

**Week 3 – Build a CI Pipeline**
