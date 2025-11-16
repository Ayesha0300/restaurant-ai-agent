# Quickstart: Basic Conversational Agent

This document provides a quick overview of how to use the Basic Conversational Agent API.

## API Endpoint

`POST /api/conversation`

## Request

Send a POST request to `/api/conversation` with a JSON body containing the user's ID and question:

```json
{
  "userId": "user-123",
  "question": "What are your business hours?"
}
```

## Response

The API will return a JSON object with the agent's response:

```json
{
  "response": "We are open from 9am to 10pm, Monday to Saturday."
}
```
