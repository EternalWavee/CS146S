import os
import pytest

from ..app.services.extract import extract_action_items
from ..app.services.extract import extract_action_items_llm

def test_extract_bullets_and_checkboxes():
    text = """
    Notes from meeting:
    - [ ] Set up database
    * implement API extract endpoint
    1. Write tests
    Some narrative sentence.
    """.strip()

    items = extract_action_items(text)
    assert "Set up database" in items
    assert "implement API extract endpoint" in items
    assert "Write tests" in items

def test_llm_extract_bullets():
    text = """
      - [ ] Set up database
      * implement API endpoint
      1. Write tests
      """.strip()

    result = extract_action_items_llm(text)
    assert "Set up database" in result
    assert "implement API endpoint" in result
    assert "Write tests" in result

def test_extract_llm_keywords():
    text = """
      todo: Finish the report
      action: Review PRs
      next: Call mom
    """.strip()

    items = extract_action_items_llm(text)
    assert "Finish the report" in items
    assert "Review PRs" in items
    assert "Call mom" in items

def test_extract_llm_empty():
    items = extract_action_items_llm("")
    assert items == []