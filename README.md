# SHL Conversational Assessment Recommender

A FastAPI-based conversational agent that recommends SHL assessments based on hiring requirements.

The system accepts a stateless conversation history and returns grounded SHL assessment recommendations with real catalog URLs.

---

# Features

- Conversational recommendation flow
- SHL catalog-based retrieval
- Stateless FastAPI API
- Clarification for vague queries
- Recommendation refinement
- Comparison support
- Refusal handling for off-topic requests
- Structured JSON responses
- Real SHL assessment URLs

---

# Tech Stack

- Python
- FastAPI
- Selenium
- BeautifulSoup
- JSON
- Pytest

---

# Project Structure

```text
shl_assessment_agent/
│
├── app/
│   ├── main.py
│   ├── agent.py
│   ├── retrieval.py
│   ├── prompts.py
│   ├── scraper.py
│
├── data/
│   └── catalog.json
│
├── tests/
│   └── test_chat.py
│
├── requirements.txt
├── README.md
├── APPROACH.md
└── .env
```

---

# Setup Instructions

## 1. Create Virtual Environment

```bash
python -m venv venv
```

---

## 2. Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Run FastAPI Server

```bash
uvicorn app.main:app --reload
```

---

# API Endpoints

## Health Check

### Endpoint

```http
GET /health
```

### Response

```json
{
  "status": "ok"
}
```

---

## Chat Endpoint

### Endpoint

```http
POST /chat
```

### Request Example

```json
{
  "messages": [
    {
      "role": "user",
      "content": "Hiring a Java developer with stakeholder communication skills"
    }
  ]
}
```

### Response Example

```json
{
  "reply": "Here are suitable SHL assessments.",
  "recommendations": [
    {
      "name": "Java 8 (New)",
      "url": "https://www.shl.com/products/product-catalog/view/java-8-new/",
      "test_type": "K"
    },
    {
      "name": "OPQ32",
      "url": "https://www.shl.com/products/product-catalog/view/opq32/",
      "test_type": "P"
    }
  ],
  "end_of_conversation": true
}
```

---

# Retrieval Strategy

The recommendation pipeline uses:

- SHL catalog-based retrieval
- Keyword matching
- Metadata-based scoring
- Query relevance ranking

Recommendations are generated only from catalog data.

---

# Conversational Behaviors Supported

The agent supports:

- Clarifying vague queries
- Refining recommendations
- Comparing assessments
- Refusing off-topic prompts
- Maintaining stateless conversations

---

# Testing

Run tests using:

```bash
pytest
```

---

# Notes

- Only SHL assessments are recommended
- The API is fully stateless
- Recommendations are grounded in catalog data
- Maximum recommendation count is capped at 10