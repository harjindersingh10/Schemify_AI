# 🏛️ Schemify AI

### Smart Government Scheme Advisor Powered by Multi-Agent AI

Schemify AI is an AI-powered platform that helps citizens discover, understand, and apply for government schemes they are eligible for. The application leverages a multi-agent architecture built with LangChain, Mistral AI, Tavily Search, and web scraping to provide personalized scheme recommendations, eligibility analysis, application guidance, and report validation.

---

## 🚀 Problem Statement

Millions of citizens miss out on government benefits because they are unaware of schemes they qualify for.

Examples:

* Students miss scholarship opportunities.
* Farmers are unaware of subsidy programs.
* Women entrepreneurs do not know about funding schemes.
* Senior citizens miss pension benefits.
* Small business owners miss government incentives.

Schemify AI bridges this gap by automatically identifying relevant schemes and explaining eligibility, benefits, and application procedures in a simple and understandable format.

---

## ✨ Features

### 🔍 Scheme Discovery

Searches the web for relevant government schemes based on the user's profile.

### 📄 Scheme Reader

Reads and extracts important information from official government websites.

### ✅ Eligibility Analysis

Determines whether a user qualifies for a scheme based on:

* Age
* Income
* Occupation
* State
* Gender

### 🎯 Scheme Advisor

Provides:

* Benefits
* Financial Assistance
* Required Documents
* Application Steps
* Official Websites

### 🧠 AI Critic Agent

Validates the generated recommendations and checks for:

* Missing schemes
* Missing benefits
* Incomplete information
* Confidence score

### 📊 Interactive Dashboard

Clean and modern web interface built using:

* HTML
* CSS
* JavaScript
* FastAPI Backend

---

## 🏗️ System Architecture

```text
User Profile
      │
      ▼
Search Agent
      │
      ▼
Reader Agent
      │
      ▼
Eligibility Agent
      │
      ▼
Scheme Advisor Agent
      │
      ▼
Critic Agent
      │
      ▼
Final Personalized Report
```

---

## 🤖 Multi-Agent Workflow

### 1. Search Agent

Responsibilities:

* Search government schemes
* Search scholarships
* Search welfare programs
* Search subsidy programs

Tool Used:

* Tavily Search API

---

### 2. Reader Agent

Responsibilities:

* Visit scheme websites
* Extract important information
* Remove irrelevant content

Tools Used:

* Requests
* BeautifulSoup

---

### 3. Eligibility Agent

Responsibilities:

* Analyze user profile
* Match eligibility criteria
* Generate confidence score

---

### 4. Scheme Advisor Agent

Responsibilities:

* Explain benefits
* Provide required documents
* Generate application steps
* Share official application links

---

### 5. Critic Agent

Responsibilities:

* Validate recommendations
* Identify missing information
* Generate confidence metrics

---

## 🛠️ Tech Stack

### Frontend

* HTML5
* CSS3
* JavaScript

### Backend

* Python
* FastAPI

### AI & Agents

* LangChain
* Mistral AI
* Multi-Agent Architecture

### Search & Retrieval

* Tavily API

### Web Scraping

* BeautifulSoup
* Requests

### Validation

* Pydantic

### Environment Management

* Python Virtual Environment
* dotenv

---

## 📂 Project Structure

```text
Schemify-AI/

│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── backend/
│   ├── main.py
│   ├── agents.py
│   ├── tools.py
│   ├── schemas.py
│   ├── llm.py
│   └── .env
│
├── requirements.txt
│
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/Schemify-AI.git
```

```bash
cd Schemify-AI
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Environment

Windows:

```bash
.venv\Scripts\activate
```

Linux / Mac:

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```env
MISTRAL_API_KEY=your_mistral_api_key
TAVILY_API_KEY=your_tavily_api_key
```

---

## ▶️ Run Backend

```bash
uvicorn main:app --reload
```

Backend runs on:

```text
http://127.0.0.1:8000
```

---

## 🌐 Run Frontend

Open:

```text
frontend/index.html
```

Or use:

```bash
python -m http.server 5500
```

Then visit:

```text
http://localhost:5500
```

---

## 📈 Example User Profile

```json
{
  "age": 22,
  "state": "Tamil Nadu",
  "occupation": "Student",
  "income": 200000
}
```

---

## 🎯 Example Output

### Eligible Schemes

* National Scholarship Portal
* AICTE Scholarship

### Benefits

* Tuition Fee Assistance
* Hostel Allowance
* Direct Financial Support

### Required Documents

* Aadhaar Card
* Income Certificate
* Bonafide Certificate

### Application Steps

1. Visit official portal
2. Register account
3. Upload documents
4. Submit application

---

## 🔮 Future Enhancements

* PDF Report Generation
* Email Notifications
* Deadline Tracking Agent
* State-Specific Scheme Database
* Multilingual Support

  * English
  * Hindi
  * Tamil
* LangGraph Integration
* RAG-Based Knowledge Base
* Voice Assistant Support

---

## 💡 Why Schemify AI?

Schemify AI combines Artificial Intelligence, Multi-Agent Systems, and Government Scheme Discovery into a single platform that helps citizens quickly find benefits they deserve without manually searching through multiple government portals.

---

## 👨‍💻 Author

Harjinder Singh

Passionate about:

* Artificial Intelligence
* Data Engineering
* Multi-Agent Systems
* Cloud Technologies
