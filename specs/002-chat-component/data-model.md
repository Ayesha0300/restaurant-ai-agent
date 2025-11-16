# Data Model for Chat Component

**Date**: 2025-11-03

## Summary

The Chat Component primarily consumes and displays data provided by the backend API. The core data entities are messages and user input, which are structured according to the API contracts defined in `openapi.yaml`.

## Key Entities

### Message

- **Description**: Represents a single message in the chat conversation.
- **Attributes**:
    - `id`: Unique identifier for the message (string).
    - `sender`: The sender of the message (e.g., "user", "agent") (string).
    - `type`: The type of message content (e.g., "text", "list", "image", "button") (string).
    - `content`: The actual content of the message, structure varies by `type` (any).
    - `timestamp`: When the message was sent (string, ISO 8601 format).

### User Input

- **Description**: Represents the text input provided by the user.
- **Attributes**:
    - `text`: The message text entered by the user (string).

## Relationships

- Messages are part of a conversation history.
- User input generates new messages.

## Data Flow

- Frontend sends user input to the backend API.
- Backend API processes input, interacts with the AI agent, and returns messages to the frontend.
- Frontend displays messages to the user.

## Reference

- For detailed API contract definitions, refer to `specs/001-conversational-agent/contracts/openapi.yaml`.
