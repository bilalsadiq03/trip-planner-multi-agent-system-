# TrulyMadly GenAI Multi-Agent Assignment

This project is a **multi-agent system** built with **FastAPI** that demonstrates planning, execution, and verification using an LLM with **structured outputs** and **real third-party APIs**.

The system takes a user request (e.g., planning a date or trip), breaks it into steps using a **Planner Agent**, executes those steps using real APIs via an **Executor Agent**, and validates the result using a **Verifier Agent**.

---

## Features

- Multi-agent architecture (Planner, Executor, Verifier)  
- Uses LLM with **structured JSON outputs**  
- Integrates **2 real third-party APIs**  
  - OpenWeather API (weather data)  
  - Foursquare Places API (places discovery)  
- End-to-end working system  
- No hardcoded responses  
- Runs locally with **one command**  
- clean, modular, production-style code structure  

---

## Architecture Overview

### Agents

1. **Planner Agent**  
   - Uses the LLM to understand the user request  
   - Extracts city and budget (if available)  
   - Breaks the task into ordered steps  
   - Decides which tools (APIs) are needed  
   - Outputs a **structured plan** in JSON  

2. **Executor Agent**  
   - Reads the structured plan  
   - Calls real tools/APIs based on the plan:  
     - Weather tool → OpenWeather API  
     - Places tool → Foursquare API  
   - Collects and returns structured results  

3. **Verifier Agent**  
   - Uses the LLM to validate:  
     - Whether the plan + execution satisfy the user request  
     - Whether anything is missing or incorrect  
   - Outputs a structured **verification result** (`is_valid`, `issues`, `notes`)  

4. **Orchestrator (FastAPI)**  
   - Exposes `/plan` endpoint  
   - Runs the pipeline:  
     Planner → Executor → Verifier → Final Response  

---

## Project Structure
```markdown
trulymadly-genai-assignment/
├── main.py
├── llm_client.py
├── schemas.py
├── requirements.txt
├── .env.example
├── README.md
├── agents/
│   ├── __init__.py
│   ├── planner.py
│   ├── executor.py
│   └── verifier.py
└── tools/
    ├── __init__.py
    ├── weather.py
    └── places.py
```
---

## Environment Variables

Create a `.env` file in the project root (copy from `.env.example`):

```ini
OPENAI_API_KEY=your_openai_api_key_here
OPENWEATHER_API_KEY=your_openweather_api_key_here
FOURSQUARE_API_KEY=your_foursquare_api_key_here
OPENAI_MODEL=gpt-4o-mini
```

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/bilalsadiq03/trip-planner-multi-agent-system-
cd trip-planner-multi-agent-system-
```

### 2. Create virtual environment (optional but recommended)
```bash 
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables
```bash
cp .env.example .env
```

### 5. Run the Project
```bash
uvicorn main:app --reload
```

The Server will start at: [http://127.0.0.1:800](http://127.0.0.1:8000)

Open Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## How to Use 
User /plan endpoint with a json body like:
```json
{
  "query": "Plan a 1-day date in Delhi under 2000 INR"
}
```
The System will:
- Create a structured plan (Planner Agent)
- Call real APIs to fetch data (Executor Agent)
- Verify the result using the LLM (Verifier Agent)
- Return a complete structured response

--

## Integrated APIs
- OpenAI API → LLM for planning and verification (structured outputs)
- OpenWeather API → Fetches real-time weather data
- Foursquare Places API → Fetches places like cafes, attractions, etc.

