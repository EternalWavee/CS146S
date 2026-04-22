# Action Item Extractor

A FastAPI + SQLite application that converts free-form notes into enumerated action items using both heuristic rules and LLM-powered extraction.

## Overview

This application extracts actionable items from text input. It supports two extraction methods:
- **Heuristic extraction**: Uses pattern matching for bullets, keywords, and checkboxes
- **LLM extraction**: Uses a language model (Minimax) for semantic understanding

## Features

- Extract action items from plain text
- Save notes to SQLite database
- Mark action items as complete
- List all saved notes
- Toggle between heuristic and LLM extraction

## Setup

### Prerequisites

- Python 3.10+
- Poetry (optional, or use pip)

### Installation

1. Clone the repository
2. Install dependencies:

```bash
pip install fastapi uvicorn sqlalchemy pydantic python-dotenv openai
```

Or with Poetry:

```bash
poetry install
```

### Configuration

Create a `.env` file in the `week2` directory:

```
MINIMAX_API_KEY=your_api_key_here
```

## Running the Application

```bash
cd assignments/week2
poetry run uvicorn app.main:app --reload
```

Or with pip:

```bash
python -m uvicorn app.main:app --reload
```

The application will be available at http://127.0.0.1:8000/

## API Endpoints

### Action Items

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/action-items/extract` | Extract action items using heuristic rules |
| POST | `/action-items/extract-llm` | Extract action items using LLM |
| GET | `/action-items` | List all action items |
| POST | `/action-items/{id}/done` | Mark an action item as complete |

### Notes

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/notes` | Create a new note |
| GET | `/notes` | List all notes |
| GET | `/notes/{id}` | Get a specific note |

## Usage

1. Enter text containing action items in the textarea
2. Optionally check "Save as note" to store the input
3. Click:
   - **Extract**: Use heuristic pattern matching
   - **Extract LLM**: Use AI-powered extraction
   - **List Notes**: View all saved notes

## Testing

Run tests with pytest:

```bash
cd assignments/week2
pytest tests/test_extract.py -v
```

## Project Structure

```
week2/
├── app/
│   ├── main.py           # FastAPI application entry point
│   ├── db.py             # SQLite database operations
│   ├── routers/
│   │   ├── action_items.py  # Action item endpoints
│   │   └── notes.py         # Note endpoints
│   └── services/
│       └── extract.py    # Extraction logic (heuristic + LLM)
├── frontend/
│   └── index.html        # Web UI
├── tests/
│   └── test_extract.py   # Unit tests
└── data/                 # SQLite database (created at runtime)
```

## Tech Stack

- **Backend**: FastAPI
- **Database**: SQLite
- **LLM**: Minimax (via OpenAI-compatible API)
- **Frontend**: Vanilla HTML/JS
