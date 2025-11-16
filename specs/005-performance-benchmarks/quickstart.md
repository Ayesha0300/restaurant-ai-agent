# Quickstart for Performance Benchmarks

**Date**: 2025-11-03

## Overview

This document provides a quick guide to set up and run performance benchmarks for "The Golden Plate AI" project.

## Prerequisites

- Python (version 3.10 or higher)
- pip or poetry
- Node.js (version 18 or higher)
- npm or yarn
- Google Chrome browser (for Lighthouse)

## Setup Benchmarking Environment

### Backend API Performance (Locust)

1.  **Install Locust**:
    ```bash
    pip install locust
    ```

2.  **Create Locustfile**:
    Create a `locustfile.py` in your project root (or a dedicated `performance_tests` directory) to define user behavior.
    Example `locustfile.py` for `/menu` endpoint:
    ```python
    from locust import HttpUser, task, between

    class WebsiteUser(HttpUser):
        wait_time = between(1, 2) # Users wait 1 to 2 seconds between tasks

        @task
        def get_menu(self):
            self.client.get("/menu")
    ```

### Frontend Performance (Lighthouse, WebPageTest)

1.  **Lighthouse**:
    Lighthouse is built into Chrome DevTools.
    - Open Chrome DevTools (F12 or Ctrl+Shift+I).
    - Go to the "Lighthouse" tab.
    - Select categories (e.g., Performance) and device (Mobile/Desktop).
    - Click "Analyze page load".

2.  **WebPageTest**:
    - Visit [https://www.webpagetest.org/](https://www.webpagetest.org/).
    - Enter your application URL.
    - Configure test settings (location, browser, connection speed).
    - Click "Start Test".

## Running Benchmarks

### Backend API Performance

1.  **Start FastAPI Backend**:
    Ensure your FastAPI backend is running (e.g., `uvicorn main:app --reload`).

2.  **Run Locust**:
    Navigate to the directory containing your `locustfile.py` and run:
    ```bash
    locust -f locustfile.py
    ```
    Open your browser to `http://localhost:8089` (default Locust UI) to start and monitor the test.

### Frontend Performance

1.  **Lighthouse**:
    Run analysis directly from Chrome DevTools.

2.  **WebPageTest**:
    Run analysis from the WebPageTest website.

## Reporting and Analysis

- Locust provides real-time statistics and downloadable CSV reports.
- Lighthouse generates a detailed report within DevTools.
- WebPageTest provides comprehensive reports with waterfall charts and video recordings.
- Integrate these tools into your CI/CD pipeline (e.g., GitHub Actions) to automate performance testing and track metrics over time.
