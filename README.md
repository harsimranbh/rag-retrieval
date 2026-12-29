# RAG Retrieval

A hands-on learning project for building an end-to-end agent that retrieves information about RAG research and emerging trends.

# Gemini AI Agent Playground

A hands-on Python project for learning how to build
AI-powered applications using Google's Gemini API.

## Project Overview

This repository demonstrates:

- Gemini API integration
- Structured data extraction using Pydantic
- Function calling
- Multi-turn conversations
- API timeout handling
- Exponential backoff
- Rate-limit handling
- Token usage and cost tracking

## Technology Stack

- Python
- Google Gemini API
- Google Gen AI SDK
- Pydantic
- uv
- Git

## Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd rag-retrieval
```

Install dependencies:

```bash
uv sync
```

## Environment Configuration

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=gemini-2.5-flash
```

Never commit API keys to Git.

## Learning Sessions

### Session 1: Project Setup

- Git repository
- uv environment
- Gemini API configuration
- Messages and streaming

### Session 2: Structured Extraction

- Pydantic models
- JSON validation
- Automatic retries

### Session 3: Function Calling

- Calculator tool
- File-search tool
- Multi-turn conversations

### Session 4: API Reliability

- Timeouts
- Exponential backoff
- Rate-limit handling
- Token usage logging
- Cost estimation

## Running Examples

Run an example:

```bash
uv run python 01_basic_call.py
```

Adjust the filename to run other examples.

## Capstone Project

A hands-on learning project for building an end-to-end agent that retrieves information about RAG research and emerging trends.

## Future Improvements

- Document search
- Retrieval-augmented generation (RAG)
- Automated testing
- Evaluation pipelines
- Deployment

## License

For educational use.