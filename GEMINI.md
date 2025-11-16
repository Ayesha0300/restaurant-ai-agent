# GEMINI Project Context

This document provides a comprehensive overview of the project to be used as instructional context for future interactions with the Gemini AI.

## Project Overview

This is a [Next.js](https://nextjs.org/) project bootstrapped with [`create-next-app`](https://nextjs.org/docs/app/api-reference/cli/create-next-app). It is a web application built with React and TypeScript. The project is configured with Tailwind CSS for styling.

**Key Technologies:**

*   **Framework:** Next.js 16.0.1
*   **Language:** TypeScript 5
*   **UI Library:** React 19.2.0
*   **Styling:** Tailwind CSS 4
*   **Linting:** ESLint 9

**Architecture:**

The project follows the standard Next.js `app` directory structure. The main page is `app/page.tsx` and the layout is defined in `app/layout.tsx`. The `tsconfig.json` is configured with paths aliasing `@/*` to the root directory.

## Building and Running

The following scripts are available in `package.json`:

*   `npm run dev`: Starts the development server at `http://localhost:3000`.
*   `npm run build`: Creates a production build of the application.
*   `npm run start`: Starts the production server.
*   `npm run lint`: Lints the codebase using ESLint.

## Development Conventions

*   **Coding Style:** The project uses the `eslint-config-next` configuration for ESLint, which enforces the recommended Next.js coding style.
*   **Testing:** There are no testing frameworks configured in the project.
*   **Contribution:** There are no contribution guidelines specified in the project.
