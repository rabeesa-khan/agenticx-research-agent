# AI Research Agent

An AI-powered research assistant that searches the web, analyzes relevant information, and generates structured answers with source citations.

## Live Demo

**Try the application:**  
https://agenticx-research-agent.streamlit.app/

## Overview

AI Research Agent is a tool-using research application built with Python, Streamlit, Google Gemini, and Tavily.

It accepts a research question, retrieves relevant web results through Tavily, and uses Google Gemini to generate a structured answer based on the collected information.

The application also validates citation references, displays source information, and tracks execution performance.

## Features

- **Web Search:** Retrieves relevant web results using the Tavily Search API.
- **AI-Powered Analysis:** Uses Google Gemini to generate structured research answers.
- **Source Citations:** Includes numbered source references such as `[1]` and `[2]`.
- **Citation Validation:** Checks whether citation numbers correspond to available sources.
- **URL Normalization:** Normalizes URLs and filters duplicate search results.
- **Research History:** Keeps recent research questions available during the current session.
- **Performance Metrics:** Displays search duration, generation duration, total execution time, and source count.
- **Interactive Dashboard:** Provides a redesigned dark-themed interface built with Streamlit.
- **Error Handling:** Handles missing API keys, empty questions, and API generation failures.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | User interface |
| Google Gemini API | AI-powered answer generation |
| Tavily API | Web search |
| python-dotenv | Environment variable management |
| unittest | Automated testing |

## Project Structure

```text
agenticx-research-agent/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── agent.py
│   └── tools/
│       ├── __init__.py
│       └── search.py
│
├── tests/
│   └── test_agent.py
│
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── test_agent.py
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Google Gemini API key
- Tavily API key

### 1. Clone the repository

```bash
git clone https://github.com/rabeesa-khan/agenticx-research-agent.git
cd agenticx-research-agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root directory using `.env.example` as a reference.

Add your API keys:

```env
LLM_API_KEY=your_gemini_api_key
SEARCH_API_KEY=your_tavily_api_key
```

Replace the placeholder values with your own API keys.

**Security:** Never commit your `.env` file or expose API keys publicly.

### 6. Run the application

```bash
streamlit run app/main.py
```

Streamlit will provide a local URL where the application can be accessed.

## How It Works

1. The user submits a research question through the Streamlit interface.
2. The application sends the question to the Tavily search tool.
3. Search results are collected, cleaned, and ranked.
4. The research context is passed to Google Gemini.
5. Gemini generates a structured answer using the supplied search results.
6. The application validates citation numbers against the available sources.
7. The final answer, source references, and performance metrics are displayed.

## Automated Testing

The project uses Python's built-in `unittest` framework.

Run the test suite:

```bash
python -m unittest discover -s tests -v
```

The current test suite contains six tests covering:

- Valid citation references
- Invalid citation references
- Zero citation references
- Answers without citations
- URL normalization
- URL fragment removal

**Previously verified test status:** 6 tests passed.

## Limitations

- Citation validation checks reference numbers but does not independently verify whether each claim is supported by its cited source.
- Answer quality depends on the relevance and reliability of retrieved search results.
- Research history is session-based and is not permanently stored.
- API rate limits and service availability can affect execution.
- The application requires valid API credentials.

## Future Improvements

- Semantic verification of citations
- More advanced source relevance filtering
- Research report export
- Persistent research history
- Expanded automated test coverage
- Improved handling of API failures

## Internship Project

Developed as part of the **AgenticX AI Agents & Automation Internship**.

**GitHub Repository:**  
https://github.com/rabeesa-khan/agenticx-research-agent

**Live Application:**  
https://agenticx-research-agent.streamlit.app/
