# GitHub Repository Dashboard

A Python project that retrieves GitHub repository information using the GitHub REST API, saves the data as JSON, and displays it in a responsive web dashboard.

**Live Demo:** https://nasimnb.github.io/repo-dashboard/

## Features

- Retrieve GitHub repositories using the GitHub REST API.
- Display repository names and descriptions.
- Show stars, forks, and programming languages.
- Save repository information as JSON.
- Search repositories by name or description.
- Handle HTTP and connection errors.
- Automated testing with Pytest and Mock.
- Code quality checks with Ruff.
- Continuous Integration (CI) with GitHub Actions.
- Automatic deployment with GitHub Pages.

## Project Structure

```text
repo-dashboard/
│
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── static.yml
│
├── dashboard/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── data/
│   └── repositories.json
│
├── src/
│   └── github_client.py
│
├── tests/
│   └── test_github_client.py
│
├── main.py
├── requirements.txt
├── requirements-dev.txt
└── .gitignore
```

## Requirements

- Python 3.10
- Git
- Internet connection

## Installation

Clone the repository:

```bash
git clone https://github.com/nasimnb/repo-dashboard.git
cd repo-dashboard
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
```

## Run the Project

Run the Python application:

```bash
python main.py
```

Enter a GitHub username when prompted.

The application retrieves repository information and saves it to:

```text
data/repositories.json
```

## Run the Dashboard Locally

Start a local web server from the project root:

```bash
python -m http.server 8000
```

Open this URL in your browser:

```text
http://localhost:8000/dashboard/
```

## Testing

Run the tests:

```bash
python -m pytest -v
```

The tests use `unittest.mock` to simulate API responses without making real HTTP requests.

## Code Quality

Run Ruff:

```bash
ruff check .
```

## CI/CD Pipeline

This project uses GitHub Actions for Continuous Integration and deployment.

### Continuous Integration (CI)

Workflow: `.github/workflows/ci.yml`

Triggered by:
- Push to the `main` branch.
- Pull requests targeting `main`.

Pipeline steps:

1. Checkout the repository.
2. Set up Python 3.10.
3. Install dependencies.
4. Run Ruff.
5. Run Pytest.

### Continuous Deployment (CD)

Workflow: `.github/workflows/static.yml`

Triggered by:
- Push to the `main` branch.
- Manual workflow dispatch.

Deployment steps:

1. Checkout the repository.
2. Prepare the website files.
3. Copy dashboard files and repository JSON data.
4. Upload the website artifact.
5. Deploy the artifact to GitHub Pages.

**Live Dashboard:**

https://nasimnb.github.io/repo-dashboard/

## Technologies Used

- Python
- Requests
- Git
- GitHub REST API
- HTML
- CSS
- JavaScript
- Pytest
- Mock
- Ruff
- GitHub Actions
- GitHub Pages

## Author

Created as a practical project for learning Python, API integration, testing, GitHub Actions, and CI/CD.
