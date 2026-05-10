
---

# ✅ `APPROACH.md`

Put this inside:

```md id="approach_content"
# Approach Document

## Overview

The project implements a conversational SHL assessment recommendation agent using FastAPI.

The system accepts stateless conversation history and recommends relevant SHL assessments grounded in catalog data.

---

# Architecture

The solution uses a modular architecture:

- `main.py`
  - FastAPI endpoints
- `agent.py`
  - Conversation orchestration
- `retrieval.py`
  - Catalog retrieval and ranking
- `scraper.py`
  - SHL catalog scraping
- `catalog.json`
  - Assessment dataset

---

# Retrieval Strategy

The SHL catalog was scraped and stored locally in JSON format.

Recommendations are generated using:

- keyword matching
- metadata-based scoring
- query relevance ranking

The retrieval pipeline prioritizes:

- technical skills
- personality requirements
- communication requirements

---

# Conversational Design

The agent supports:

- clarification for vague queries
- recommendation generation
- refinement handling
- comparison requests
- refusal handling for off-topic prompts

The API is fully stateless.

Each request includes the complete conversation history.

---

# Prompt Design

The system combines:

- user query
- prior conversation history
- retrieval results

to generate grounded recommendations.

Prompt instructions restrict recommendations to SHL catalog items only.

---

# Evaluation Approach

The system was tested using:

- vague queries
- technical hiring requests
- personality assessment requests
- refinement scenarios
- comparison prompts

Schema validation was also verified for all responses.

---

# Tradeoffs

A lightweight keyword-based retrieval approach was chosen instead of embeddings/vector databases to maintain simplicity and fast response times.

The catalog was partially enriched manually to improve recommendation quality for technical roles.

---

# Tools Used

- Python
- FastAPI
- Selenium
- BeautifulSoup
- JSON