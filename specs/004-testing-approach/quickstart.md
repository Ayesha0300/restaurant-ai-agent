# Quickstart for Testing Approach

**Date**: 2025-11-03

## Overview

This document provides a quick guide to set up the testing environment and run tests for "The Golden Plate AI" project.

## Prerequisites

- Node.js (version 18 or higher)
- Python (version 3.10 or higher)
- npm or yarn
- pip or poetry

## Setup Testing Environment

### Frontend (Next.js/React)

1.  **Install JavaScript Dependencies**:
    Navigate to the `frontend` directory and install the necessary packages:
    ```bash
    cd frontend
    npm install
    # or yarn install
    ```
    This will install Jest, React Testing Library, Playwright, ESLint, and Prettier.

2.  **Configure Playwright**:
    If not already configured, initialize Playwright:
    ```bash
    npx playwright install
    ```

### Backend (FastAPI/Python)

1.  **Install Python Dependencies**:
    Navigate to the `backend` directory (or project root if backend is not in a separate directory) and install the necessary packages:
    ```bash
    # Assuming backend is in the project root for now
    pip install -r requirements.txt
    # or poetry install
    ```
    This will install Pytest, httpx, Ruff, and MyPy.

## Running Tests

### Unit and Integration Tests

1.  **Frontend Tests**:
    Navigate to the `frontend` directory and run:
    ```bash
    npm test
    # or yarn test
    ```
    To run tests in watch mode:
    ```bash
    npm test -- --watch
    # or yarn test --watch
    ```

2.  **Backend Tests**:
    Navigate to the `backend` directory (or project root) and run:
    ```bash
    pytest
    ```
    To run specific tests:
    ```bash
    pytest tests/path/to/your_test.py
    ```

### End-to-End (E2E) Tests

1.  **Run Playwright Tests**:
    Navigate to the `frontend` directory and run:
    ```bash
    npx playwright test
    ```
    To run tests with UI mode:
    ```bash
    npx playwright test --ui
    ```

### Linting and Static Analysis

1.  **Frontend Linting**:
    Navigate to the `frontend` directory and run:
    ```bash
    npm run lint
    # or yarn lint
    ```

2.  **Backend Linting and Type Checking**:
    Navigate to the `backend` directory (or project root) and run:
    ```bash
    ruff check .
    mypy .
    ```

## Continuous Integration (CI)

- Refer to the `.github/workflows` directory for GitHub Actions configurations to see how tests are automatically run on every push and pull request.
