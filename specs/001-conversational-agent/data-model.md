# Data Model: Basic Conversational Agent

This document describes the data model for the Basic Conversational Agent feature.

## Entities

### User

Represents a user interacting with the conversational agent.

**Fields**:

- `id`: (string) A unique identifier for the user.

### Question

Represents a question asked by the user.

**Fields**:

- `id`: (string) A unique identifier for the question.
- `userId`: (string) The ID of the user who asked the question.
- `text`: (string) The text of the question.
- `timestamp`: (datetime) The time the question was asked.

### Response

Represents a response from the conversational agent.

**Fields**:

- `id`: (string) A unique identifier for the response.
- `questionId`: (string) The ID of the question this response is for.
- `text`: (string) The text of the response.
- `timestamp`: (datetime) The time the response was given.
