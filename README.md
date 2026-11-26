# Multi-Agent Research System

A Python-based multi-agent system built with **LangGraph** and **Google Gemini**. It demonstrates how multiple specialized AI agents can collaborate to investigate a question, analyze findings, and produce a structured report.

## Overview

The system consists of three specialized agents:

- **Researcher Agent:** Investigates the given question and identifies relevant findings as individual claims.
- **Analyst Agent:** Processes the collected claims and organizes them into a structured analysis report.
- **Supervisor Agent:** Evaluates the current workflow state and decides which agent should execute next.

The agents communicate through a shared state managed by LangGraph, allowing the supervisor to control the execution flow until the analysis is complete.

## Architecture

```mermaid
flowchart TD
    A([Start]) --> B[Supervisor Agent]
    B --> C{Next Agent}
    C -->|Research Required| D[Researcher Agent]
    C -->|Analysis Required| E[Analyst Agent]
    C -->|Complete| F([End])
    D --> B
    E --> B
```

### Workflow

1. The supervisor evaluates the initial state.
2. If research evidence is missing or insufficient, it delegates the task to the researcher.
3. The researcher generates relevant claims and updates the shared state.
4. The supervisor evaluates the updated state and delegates the task to the analyst when appropriate.
5. The analyst converts the collected evidence into a structured report.
6. The supervisor evaluates the analysis and either requests further work or terminates the workflow.

## Tech Stack

- **Python** – Core programming language
- **LangGraph** – Multi-agent orchestration and workflow management
- **LangChain Google GenAI** – Integration with Google's Gemini models
- **Pydantic** – Structured LLM outputs
- **python-dotenv** – Environment variable management

## Project Structure

```text
multiagent_system/
│
├── analyst.py         # Analysis agent
├── graph.py           # LangGraph workflow definition
├── llm.py             # Gemini model configuration
├── main.py            # Application entry point
├── researcher.py      # Research agent
├── state.py           # Shared graph state definition
├── supervisor.py      # Agent coordination and routing
├── requirements.txt   # Project dependencies
└── .env               # Environment variables
```

## Getting Started

### Prerequisites

- Python 3.10+
- Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/samudra3/multiagent_system.git
cd multiagent_system
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Linux / macOS**
```bash
source venv/bin/activate
```

**Windows**
```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

### 5. Run the application

```bash
python main.py
```

The current entry point runs the workflow with a predefined research question and prints the resulting graph state.

## Key Concepts Demonstrated

- Multi-agent collaboration
- Agent specialization and task delegation
- Supervisor-based routing
- Shared state management
- Conditional edges in LangGraph
- Structured LLM responses using Pydantic
- Iterative agent execution and workflow termination

## Purpose

This project explores the fundamentals of multi-agent systems and demonstrates how specialized AI agents can work together through a controlled workflow rather than relying on a single LLM call.
