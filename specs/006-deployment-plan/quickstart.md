# Quickstart for Deployment Plan

**Date**: 2025-11-03

## Overview

This document provides a quick guide to set up and execute the deployment process for "The Golden Plate AI" application.

## Prerequisites

-   Access to Render account (for backend deployment)
-   Access to Vercel account (for frontend deployment)
-   GitHub repository connected to Render and Vercel
-   Domain name configured with DNS provider

## Deployment Steps

### 1. Backend Deployment (Render)

1.  **Connect GitHub Repository**:
    -   Log in to Render.
    -   Go to "New" -> "Web Service".
    -   Connect your GitHub repository containing the FastAPI backend.
2.  **Configure Web Service**:
    -   **Name**: `golden-plate-backend`
    -   **Region**: Choose a region close to your users.
    -   **Branch**: `main` (or your deployment branch)
    -   **Root Directory**: (Leave empty if your FastAPI app is at the repo root, otherwise specify e.g., `backend/`)
    -   **Runtime**: Python 3
    -   **Build Command**: `pip install -r requirements.txt`
    -   **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT` (Adjust `main:app` if your FastAPI app is in a different file/variable)
3.  **Environment Variables (Secrets)**:
    -   Add all necessary environment variables (e.g., `GEMINI_API_KEY`, database connection strings, Stripe API keys) in Render's environment settings. Mark sensitive variables as secrets.
4.  **Database (PostgreSQL)**:
    -   If migrating from SQLite, create a new PostgreSQL database in Render (or your chosen provider).
    -   Update your backend's database connection string to point to the PostgreSQL database.
    -   Run Alembic migrations (see Database Migration Strategy below).
5.  **Deploy**:
    -   Click "Create Web Service". Render will automatically build and deploy your backend.

### 2. Frontend Deployment (Vercel)

1.  **Connect GitHub Repository**:
    -   Log in to Vercel.
    -   Go to "Add New" -> "Project".
    -   Import your GitHub repository containing the Next.js frontend.
2.  **Configure Project**:
    -   Vercel will usually auto-detect Next.js.
    -   **Root Directory**: (Leave empty if your Next.js app is at the repo root, otherwise specify e.g., `frontend/`)
    -   **Build & Output Settings**: Usually default settings are fine for Next.js.
3.  **Environment Variables**:
    -   Add all necessary environment variables (e.g., `NEXT_PUBLIC_API_BASE_URL` pointing to your Render backend URL) in Vercel's environment settings.
4.  **Deploy**:
    -   Click "Deploy". Vercel will build and deploy your frontend.

### 3. Database Migration Strategy (Alembic)

1.  **Install Alembic**:
    ```bash
    pip install alembic
    ```
2.  **Initialize Alembic**:
    ```bash
    alembic init migrations
    ```
3.  **Configure `alembic.ini`**:
    -   Update `sqlalchemy.url` in `alembic.ini` to point to your PostgreSQL database.
4.  **Create Migration Script**:
    -   Generate a migration script based on your SQLAlchemy models:
        ```bash
        alembic revision --autogenerate -m "Initial migration"
        ```
5.  **Apply Migrations**:
    -   Run migrations on your deployed database:
        ```bash
        alembic upgrade head
        ```
    -   This should be part of your backend's build or deploy command on Render.

### 4. Secrets Management

-   **Render**: Use Render's built-in environment variable management. Mark sensitive variables as "Secret".
-   **Vercel**: Use Vercel's built-in environment variable management. Mark sensitive variables as "Secret".
-   **Local Development**: Use a `.env` file (as we've already set up).

### 5. Post-Deployment Verification

1.  **Access Application**:
    -   Navigate to your Vercel frontend URL (or custom domain).
2.  **Test Core Functionalities**:
    -   Send a chat message.
    -   Browse the menu.
    -   Attempt to book a table.
    -   Place a test order.
    -   Initiate a test payment.
3.  **Check Logs**:
    -   Monitor Render and Vercel logs for any errors or warnings.

### 6. Monitoring Setup

-   **Render**: Utilize Render's built-in logging and metrics dashboards.
-   **Vercel**: Utilize Vercel's built-in logging and analytics.
-   **Sentry**: Integrate Sentry SDKs into both frontend and backend for advanced error tracking.

### 7. Rollback Procedure

-   **Render**: Use Render's "Rollback" feature to revert to a previous successful deploy.
-   **Vercel**: Use Vercel's "Rollback" feature to revert to a previous successful deploy.
-   **Database**: If a database migration caused issues, use `alembic downgrade <revision_id>` to revert the database schema.

### 8. Domain Configuration and SSL/HTTPS

-   **Render**: Add custom domains in Render's settings. SSL certificates are automatically provisioned.
-   **Vercel**: Add custom domains in Vercel's settings. SSL certificates are automatically provisioned.
-   **DNS Provider**: Update your DNS records (e.g., A records, CNAME records) to point to Render and Vercel as per their instructions.
