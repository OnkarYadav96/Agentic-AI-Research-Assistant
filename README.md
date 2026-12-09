# Agentic AI Research Assistant

An AI-powered research assistant that automates web research, evidence analysis, and structured report generation using a multi-agent workflow built with **LangGraph, LangChain, Groq, FastAPI, and Streamlit**.

## Overview

The Agentic AI Research Assistant allows users to submit a research question through a Streamlit interface. The frontend sends the question to a FastAPI backend, which executes a sequential LangGraph workflow consisting of three specialized agents:

1. **Researcher Agent** – Searches the web using DDGS search backends, gathers relevant information, and summarizes findings with source attribution using Groq.
2. **Analyst Agent** – Evaluates the collected evidence, identifies key insights and trends, and analyzes the relevance and limitations of the research findings.
3. **Writer Agent** – Converts the research and analysis into a structured, evidence-grounded report with conclusions and recommendations.

The application displays research findings, analysis, sources, and the final report. Users can also download the generated report in Markdown format and access a LangSmith observability link to inspect the workflow.

## Architecture Overview

The application follows a frontend-backend architecture with a sequential multi-agent research pipeline.

```mermaid
flowchart TD
    A[User] --> B[Streamlit Frontend]
    B -->|POST /research| C[FastAPI Backend]
    C --> D[LangGraph Workflow]

    D --> E[Researcher Agent]
    E --> F[DDGS Web Search]
    F --> G[Web Research Findings]
    G --> H[Groq LLM]

    H --> I[Analyst Agent]
    I --> J[Evidence Analysis using Groq]

    J --> K[Writer Agent]
    K --> L[Structured Report using Groq]

    L --> M[Research Results]
    M --> B

    B --> N[Findings and Analysis]
    B --> O[Source References]
    B --> P[Markdown Report Download]
    B --> Q[LangSmith Observability Link]
```

## Workflow

### 1. User Research Query

The user submits a research question through the Streamlit frontend.

### 2. API Request

The Streamlit application sends the research question to the FastAPI backend through the `POST /research` endpoint.

### 3. LangGraph Orchestration

The FastAPI endpoint executes a LangGraph workflow that coordinates the research process through three sequential agents.

### 4. Researcher Agent

The Researcher Agent:

- Searches the web using DDGS search backends.
- Uses fallback search backends when required.
- Collects relevant web information.
- Uses Groq to summarize research findings.
- Includes source attribution for the collected information.

### 5. Analyst Agent

The Analyst Agent:

- Evaluates the collected research evidence.
- Identifies key insights and trends.
- Analyzes the relevance of the findings.
- Highlights limitations and important observations.

### 6. Writer Agent

The Writer Agent:

- Combines research findings and analysis.
- Generates a structured research report.
- Produces evidence-grounded conclusions.
- Provides recommendations based on the available findings.

### 7. Results and Observability

The Streamlit interface displays:

- Research findings
- Analytical insights
- Source references
- Structured research report
- Markdown report download
- LangSmith observability link

## Key Features

- **Multi-Agent Research Pipeline:** Specialized Researcher, Analyst, and Writer agents work together to automate research.
- **Graph-Based Workflow:** LangGraph orchestrates the sequential execution of agents.
- **Web Search Integration:** DDGS search backends retrieve relevant information from the web.
- **Fallback Search Backends:** Supports alternative search backends when the primary search method is unavailable.
- **LLM-Powered Analysis:** Groq-powered language models summarize findings, evaluate evidence, and generate reports.
- **Evidence-Grounded Research:** Research summaries and analysis use directly excerpted evidence with source attribution.
- **Structured Report Generation:** Produces organized reports containing insights, trends, limitations, and recommendations.
- **Interactive Frontend:** Streamlit provides an interface for submitting research questions and viewing results.
- **REST API Backend:** FastAPI exposes the research workflow through a validated API endpoint.
- **Report Download:** Allows users to download generated research reports in Markdown format.
- **Workflow Observability:** LangSmith provides a link to inspect and monitor the research workflow.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Agent Orchestration | LangGraph |
| LLM Framework | LangChain |
| Language Model Provider | Groq |
| Web Search | DDGS |
| Backend | FastAPI |
| Frontend | Streamlit |
| Observability | LangSmith |

## API Endpoint

### `POST /research`

Accepts a research question and executes the multi-agent research workflow.

The endpoint coordinates the Researcher, Analyst, and Writer agents and returns the generated research results to the frontend.

## Data and Evidence Handling

The research workflow uses web search results and directly excerpted evidence to support its findings and analysis.

The application does not show a database or persistent storage layer. Research results are generated as part of the request workflow and presented to the user.

## Live Demo

Try the deployed application:

[Agentic AI Research Assistant – Live App](https://agentic-ai-research-assistant-ewzdsvnygxczasyjcybj2j.streamlit.app/)

## GitHub Repository

[View Source Code](https://github.com/OnkarYadav96/Agentic-AI-Research-Assistant)

## Project Objective

The objective of this project is to demonstrate how agentic AI workflows can automate research tasks by combining web search, evidence analysis, LLM-powered reasoning, and structured report generation through a modular multi-agent architecture.


```mermaid
graph TD
    %% Define Nodes
    User([Research User])
    
    subgraph UI [User Interface]
        Streamlit[Streamlit App <br> app.py]
    end
    
    subgraph Backend [Backend API]
        FastAPI[FastAPI Service <br> api.py]
    end
    
    subgraph Orchestration [LangGraph Orchestration]
        LangGraph[LangGraph Workflow <br> workflow.py]
    end
    
    subgraph Agents [Research Agents]
        Researcher[Researcher Agent <br> researcher.py]
        Analyst[Analyst Agent <br> analyst.py]
        Writer[Writer Agent <br> writer.py]
        SearchTool[Web Search Tool <br> web_search.py]
    end
    
    subgraph External [External Integrations]
        WebSearch[Web Search Engines]
        Groq[Groq LLM]
        LangSmith[LangSmith Tracing]
    end

    %% Define Connections
    User -->|submits query| Streamlit
    Streamlit -->|posts /research| FastAPI
    FastAPI -->|calls run_research| LangGraph
    
    LangGraph -->|invokes research_topic| Researcher
    LangGraph -->|invokes analyze_research| Analyst
    LangGraph -->|invokes write_report| Writer
    
    Researcher -->|calls search_web| SearchTool
    SearchTool -->|queries DDGS text| WebSearch
    
    Researcher -->|invokes ChatGroq| Groq
    Analyst -->|invokes ChatGroq| Groq
    Writer -->|invokes ChatGroq| Groq
    
    Streamlit -.->|links dashboard| LangSmith
```




