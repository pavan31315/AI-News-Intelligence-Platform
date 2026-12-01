# AI News Intelligence Platform

An AI-powered news research platform that collects technology news from multiple RSS sources, processes and stores articles, and uses Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and AI agents to answer questions about the collected news.

The project demonstrates an end-to-end AI engineering workflow, from data ingestion and processing to semantic search, LLM-powered analysis, and agent orchestration.

## Project Overview

The platform collects news articles from multiple sources and builds a searchable knowledge base. Users can ask natural-language questions and receive answers based on relevant articles retrieved from the database.

The system combines traditional data engineering techniques with modern Generative AI technologies.

## Key Features

### 1. Automated News Ingestion
- Collects news articles from multiple RSS feeds.
- Supports BBC Technology, NPR Technology, and NASA News.
- Extracts article titles, links, publication dates, summaries, and sources.

### 2. Data Processing Pipeline
- Validates incoming articles.
- Cleans HTML content and unnecessary whitespace.
- Removes duplicate articles using article URLs.
- Stores processed articles in a SQLite database.

### 3. LLM Integration
- Integrates Google's Gemini model.
- Generates concise AI-powered news summaries.
- Classifies articles into predefined categories.
- Returns classification confidence and reasoning.

### 4. Retrieval-Augmented Generation (RAG)
- Splits article summaries into text chunks.
- Generates semantic embeddings using Sentence Transformers.
- Stores and searches embeddings using FAISS.
- Retrieves relevant news articles based on natural-language queries.
- Generates answers using retrieved news context.

### 5. LangChain AI Agent
- Implements a news research agent using LangChain.
- Provides the agent with a custom news-search tool.
- Allows the LLM to decide when to search the news knowledge base.
- Generates responses using retrieved information.

### 6. LangGraph Workflow
- Implements a state-based news research workflow.
- Uses separate nodes for searching, analyzing, and generating answers.
- Supports conditional routing.
- Includes fallback handling when no relevant articles are found.

### 7. Dynamic Tool-Calling Agent
- Uses Gemini with LangGraph.
- Allows the model to request the news-search tool.
- Executes tool calls and returns results to the model.
- Supports iterative agent reasoning and tool execution.

## System Architecture

The platform follows a modular architecture:

```mermaid
flowchart TD
    A[RSS News Sources] --> B[News Ingestion]
    B --> C[Validation and Cleaning]
    C --> D[Duplicate Removal]
    D --> E[SQLite Database]

    E --> F[Text Chunking]
    F --> G[Sentence Transformer Embeddings]
    G --> H[FAISS Vector Store]

    I[User Question] --> J[News Research Agent]
    J --> K[LangGraph Workflow]
    K --> L[News Retrieval]
    L --> H
    L --> M[Retrieved News Context]
    M --> N[Gemini LLM]
    N --> O[AI Generated Answer]

    E --> P[Article Summarization]
    E --> Q[Article Categorization]
    P --> R[Gemini LLM]
    Q --> R
```

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.11 |
| Data Ingestion | RSS, Feedparser |
| Data Processing | Python, Pandas concepts, custom processing modules |
| Database | SQLite |
| Generative AI | Google Gemini |
| LLM Integration | Google GenAI SDK |
| AI Framework | LangChain |
| Agent Orchestration | LangGraph |
| Embeddings | Sentence Transformers |
| Vector Search | FAISS |
| Numerical Processing | NumPy |
| Environment Management | Python Virtual Environment, Conda |
| Version Control | Git and GitHub |

## Project Structure

```text
AI-News-Intelligence-Platform/
│
├── src/
│   ├── config/
│   │   └── rss_sources.py
│   │
│   ├── ingestion/
│   │   └── rss_collector.py
│   │
│   ├── processing/
│   │   ├── validator.py
│   │   ├── cleaner.py
│   │   └── deduplicator.py
│   │
│   ├── storage/
│   │   └── database.py
│   │
│   ├── llm/
│   │   ├── gemini_client.py
│   │   ├── summarizer.py
│   │   └── categorizer.py
│   │
│   ├── rag/
│   │   ├── chunker.py
│   │   ├── embedder.py
│   │   ├── vector_store.py
│   │   ├── retriever.py
│   │   └── answer_generator.py
│   │
│   ├── agents/
│   │   ├── tools.py
│   │   ├── news_research_agent.py
│   │   └── langgraph_agent.py
│   │
│   └── graph/
│       ├── state.py
│       ├── nodes.py
│       └── workflow.py
│
├── data/                   # Local database and vector index
├── tests/                  # Test directory
├── docs/                   # Project documentation
│
├── run_pipeline.py
├── test_rss_collector.py
├── test_database.py
├── test_gemini.py
├── test_rag.py
├── test_news_agent.py
├── test_graph_workflow.py
├── test_graph_fallback.py
├── test_langgraph_agent.py
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.11
- Git
- Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/pavan31315/AI-News-Intelligence-Platform.git

cd AI-News-Intelligence-Platform
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Obtain an API key through Google AI Studio.

Never commit your actual `.env` file or API key to GitHub.

### 5. Run the news ingestion pipeline

```bash
python run_pipeline.py
```

This collects articles, validates and cleans them, removes duplicates, and saves the results to the local SQLite database.

### 6. Run individual tests

Examples:

```bash
python test_rss_collector.py
python test_database.py
python test_gemini.py
python test_rag.py
python test_news_agent.py
python test_graph_workflow.py
python test_graph_fallback.py
python test_langgraph_agent.py
```

Some tests require a configured Gemini API key, a populated database, or an existing FAISS vector index.

## How RAG Works in This Project

The RAG pipeline follows these steps:

1. Article summaries are split into smaller text chunks.
2. Sentence Transformers converts the chunks into numerical embeddings.
3. FAISS stores the embeddings for similarity search.
4. A user's question is converted into an embedding.
5. The retriever searches for the most relevant news chunks.
6. Retrieved information is passed to Gemini as context.
7. Gemini generates an answer based on the retrieved information.

This approach helps the language model answer questions using the platform's collected news rather than relying entirely on its pretrained knowledge.

## LangGraph Workflow

The news research workflow contains the following stages:

1. **Search Node:** Retrieves relevant articles from the FAISS knowledge base.
2. **Analysis Node:** Prepares the retrieved article context.
3. **Answer Node:** Uses Gemini to generate an answer.
4. **Fallback Node:** Handles cases where the search returns no relevant articles.

The workflow uses conditional routing to decide whether to continue with analysis or return a fallback response.

A separate dynamic LangGraph agent uses Gemini tool calling and a news-search tool to decide when to retrieve information.

## Current Project Status

**Implemented**
- RSS-based news ingestion.
- Article validation, cleaning, and deduplication.
- SQLite storage.
- Gemini integration.
- Article summarization and categorization.
- Text chunking and embedding generation.
- FAISS vector search.
- RAG-based question answering.
- LangChain news research agent.
- LangGraph state-based workflow.
- Dynamic tool-calling agent.
- Fallback handling and individual test scripts.

**Future Improvements**
- Full article content extraction instead of relying primarily on RSS summaries.
- Improved semantic retrieval and relevance filtering.
- Conversation memory and persistent agent sessions.
- Specialized multi-agent research and fact-checking workflows.
- FastAPI backend.
- Interactive web dashboard.
- Docker containerization.
- Cloud deployment.
- Expanded automated test coverage.

## Current Limitations

- The knowledge base primarily uses RSS article summaries rather than complete article text.
- News retrieval is limited to articles collected and indexed by the pipeline.
- Exact URL matching is currently used for duplicate removal.
- The dynamic LLM agent can occasionally include information beyond retrieved evidence, so its responses should be reviewed.
- The project currently runs locally and does not include a deployed API or web interface.

## Learning Objectives

This project was developed to explore practical AI engineering concepts, including:

- Building data ingestion and processing pipelines.
- Integrating Large Language Models into applications.
- Understanding embeddings and vector similarity search.
- Implementing Retrieval-Augmented Generation.
- Building tool-enabled AI agents.
- Managing state and conditional workflows with LangGraph.
- Organizing AI applications into reusable Python modules.

## Author

**Raja Pavan Kalyan Bellamkonda**

GitHub: https://github.com/pavan31315

---

This project is an ongoing learning and portfolio project focused on practical AI engineering and Generative AI application development.