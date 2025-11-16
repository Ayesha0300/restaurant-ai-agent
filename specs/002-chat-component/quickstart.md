# Quickstart for Chat Component

**Date**: 2025-11-03

## Overview

This document provides a quick guide to integrate and run the Chat Component within the Next.js frontend.

## Prerequisites

- Node.js (version 18 or higher)
- npm or yarn
- The Golden Plate AI backend running and accessible (refer to backend quickstart for details).

## Integration Steps

1.  **Install Dependencies**:
    Navigate to the `frontend` directory and install the necessary packages:
    ```bash
    cd frontend
    npm install
    # or yarn install
    ```

2.  **Place the Component**:
    Integrate the `Chat` component into your desired page or layout. For example, in `app/page.tsx`:
    ```typescript
    // app/page.tsx
    import Chat from '../components/chat/Chat'; // Adjust path as necessary

    export default function HomePage() {
      return (
        <main>
          <h1>Welcome to The Golden Plate AI</h1>
          {/* Other page content */}
          <Chat />
        </main>
      );
    }
    ```

3.  **Configure API Endpoint**:
    Ensure your frontend is configured to communicate with the backend API. This typically involves setting an environment variable for the API base URL (e.g., `NEXT_PUBLIC_API_BASE_URL`).

4.  **Run the Frontend**:
    Start the Next.js development server:
    ```bash
    npm run dev
    # or yarn dev
    ```
    The chat component should now be visible and functional on your page.

## Basic Usage

- Type a message into the input field and press Enter or click the Send button.
- Observe the AI agent's response appearing in the chat history.
- Test with sample queries like "What's on the menu?" or "I'd like to book a table."
