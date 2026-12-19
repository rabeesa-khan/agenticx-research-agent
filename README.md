# AI Research Agent

An AI-powered research assistant that retrieves information from the web and generates structured, source-referenced answers using large language models.

## Overview

The AI Research Agent takes a user's research question, retrieves relevant web results through Tavily, and uses Google Gemini to analyze the collected information and generate a research response.

The application also validates citation references and displays source information and execution performance metrics.

## Features

- **Web Search:** Retrieves relevant search results using the Tavily Search API.
- **AI-Powered Analysis:** Uses Google Gemini to generate structured research answers.
- **Source Citations:** Includes numbered references such as `[1]` and `[2]`.
- **Citation Validation:** Checks whether citation numbers correspond to available sources.
- **URL Normalization:** Normalizes URLs and filters duplicate search results.
- **Performance Metrics:** Displays search duration, generation duration, total execution time, and source count.
- **Interactive Interface:** Provides a simple research interface built with Streamlit.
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
├── .env
├── .env.example
├── .gitignore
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
git clone <repository-url>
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
pip install streamlit python-dotenv requests google-genai tavily-python
```

### 5. Configure environment variables

Create a `.env` file in the project root directory:

```env
LLM_API_KEY=your_gemini_api_key
SEARCH_API_KEY=your_tavily_api_key
```

Replace the placeholder values with your API keys.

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

Current test coverage includes:

- Valid citation references
- Invalid citation references
- Zero citation references
- Answers without citations
- URL normalization
- URL fragment removal

**Current test status:** 6 tests passed.

## Limitations

- Citation validation checks reference numbers but does not independently verify whether each claim is supported by its cited source.
- Answer quality depends on the relevance and reliability of retrieved search results.
- API rate limits and service availability can affect execution.
- The application requires valid API credentials.

## Future Improvements

- Semantic verification of citations
- More advanced source relevance filtering
- Research history and report export
- Expanded automated test coverage
- Improved handling of API failures

## Internship Project

Developed as part of the **AgenticX AI Agents & Automation Internship**.