# 🧠 AI-Powered Support Ticket Automation System

An end-to-end **AI-powered support ticket system** designed to showcase skills for an **AI Automation Engineer** role.

It:
- Receives tickets via **webhook** (from forms, CRMs, or n8n HTTP Trigger)
- Uses **LangChain + OpenAI** to classify and prioritize tickets
- Generates a **draft email reply**
- Stores tickets in **SQLite**
- Exposes clean **REST APIs** that plug directly into **n8n**

## 🧰 Tech Stack

- Python, FastAPI
- LangChain, OpenAI Chat Models
- SQLite
- n8n (for orchestration)

## 🚀 Run Locally

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open: `http://localhost:8000/docs`

## 🔁 n8n

Import `workflows/n8n-support-ticket-workflow.json` into n8n and update the API URL to point to your FastAPI server.
