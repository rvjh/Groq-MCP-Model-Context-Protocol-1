# MCP + Groq AI Assistant

An end-to-end AI Assistant project using:

- MCP (Model Context Protocol)
- Groq LLM
- FastAPI
- Tool Calling
- Agentic AI Workflow

This project demonstrates how an LLM can dynamically use external tools using MCP-style architecture.

---

# Table of Contents

- Project Overview
- Architecture
- Project Flow
- MCP Concepts
- Tool Calling Flow
- Project Structure
- Setup Instructions
- MCP Tool Creation
- Tool Registration
- Groq Integration
- API Workflow
- Testing
- Output Screenshots
- Future Improvements
- Deployment
- Learning Outcomes

---

# Project Overview

This project is a simple MCP-based AI Assistant.

The assistant can:

- Understand user queries
- Detect when tools are needed
- Execute MCP tools
- Return intelligent responses

Example:

```text
User → “What is the weather in Bangalore?”
```

The AI model understands that weather information requires an external tool.

The MCP tool executes and returns the result.

The LLM then generates the final response.

---

# Complete Architecture

```text
                ┌────────────┐
                │   User     │
                └─────┬──────┘
                      │
                      ▼
            ┌─────────────────┐
            │   FastAPI App   │
            └────────┬────────┘
                     │
                     ▼
            ┌─────────────────┐
            │    Groq LLM     │
            └────────┬────────┘
                     │
       ┌─────────────┴─────────────┐
       ▼                           ▼
┌──────────────┐         ┌────────────────┐
│ MCP Tool 1   │         │ MCP Tool 2     │
│ Weather Tool │         │ Time Tool      │
└──────────────┘         └────────────────┘
```

---

# Complete Project Flow

```text
User Query
    ↓
FastAPI Receives Request
    ↓
Groq LLM Processes Query
    ↓
LLM Detects Tool Requirement
    ↓
Tool Call Generated
    ↓
MCP Tool Executes
    ↓
Tool Returns Data
    ↓
Groq LLM Generates Final Answer
    ↓
Response Sent Back to User
```

---

# What is MCP?

MCP stands for:

```text
Model Context Protocol
```

It is a standardized way for AI systems to interact with:

- External tools
- APIs
- Databases
- Retrieval systems
- Memory systems
- Agent workflows

MCP transforms an LLM into an AI agent capable of interacting with real-world systems.

---

# MCP Concepts Used

| MCP Component | Used In This Project |
|---|---|
| Model | Groq LLM |
| Context | User Query |
| Protocol | Tool Calling |
| Tool | Weather & Time Tool |
| Execution | Python Functions |
| Orchestration | FastAPI |

---

# Project Structure

```text
mcp_groq_project/
│
├── app/
│   ├── main.py
│   ├── config.py
│   ├── groq_client.py
│   ├── prompts.py
│   └── tools.py
│
├── image/
│   ├── image1.png
│   └── image2.png
│
├── .env
├── requirements.txt
├── run.py
└── README.md
```

---

# Output Screenshots

## Swagger API Output

![Swagger Output](image/image1.png)

---

## MCP Tool Calling Output

![Tool Calling Output](image/image2.png)

---

# Tech Stack

| Component | Technology |
|---|---|
| LLM | Groq |
| Backend | FastAPI |
| Language | Python |
| Protocol | MCP |
| Validation | Pydantic |
| Tool Calling | Function Calling |

---

# Setup Instructions

## Step 1 — Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Step 2 — Install Dependencies

Install required libraries.

```bash
pip install -r requirements.txt
```

---

## Step 3 — Configure Environment Variables

Create a `.env` file.

Add:

```env
GROQ_API_KEY=your_groq_api_key
MODEL_NAME=llama-3.3-70b-versatile
```

---

# MCP Tool Creation

MCP tools are external functions that the AI model can use dynamically.

Examples:

- Weather tool
- Time tool
- Search tool
- Database tool
- RAG retrieval tool

---

# MCP Tool Flow

```text
User Query
    ↓
LLM Detects Tool Need
    ↓
Tool Call Created
    ↓
Python Tool Executes
    ↓
Tool Result Returned
    ↓
Final AI Response Generated
```

---

# Tools Used in This Project

## Weather Tool

Used for:

- Fetching weather information
- Returning city weather data

---

## Current Time Tool

Used for:

- Fetching current time
- Returning time information

---

# Tool Registration

Before the LLM can use tools, tools must be registered.

Tool registration contains:

- Tool name
- Tool description
- Parameters
- Input schema

---

# Tool Registration Flow

```text
Python Function
    ↓
Tool Schema
    ↓
Groq Tool Registration
    ↓
LLM Gains Access to Tool
```

---

# Groq Integration Flow

```text
User Query
    ↓
Groq Chat Completion API
    ↓
LLM Analysis
    ↓
Tool Call Decision
    ↓
Tool Execution
    ↓
Second LLM Call
    ↓
Final Response
```

---

# API Workflow

The FastAPI backend handles:

- Receiving requests
- Sending prompts to Groq
- Executing MCP tools
- Returning final responses

---

# End-to-End Execution Flow

## Step 1 — User Sends Query

Example:

```text
What is the weather in Bangalore?
```

---

## Step 2 — FastAPI Receives Request

The API endpoint receives the query.

---

## Step 3 — Query Sent to Groq

The query is sent to the Groq LLM.

---

## Step 4 — Groq Detects Tool Requirement

The model determines:

```text
Weather information requires external tool
```

---

## Step 5 — Tool Call Generated

Groq generates a structured tool call.

---

## Step 6 — MCP Tool Executes

The Python function executes.

---

## Step 7 — Tool Returns Data

Example:

```text
24°C Cloudy
```

---

## Step 8 — Final LLM Response

Groq generates:

```text
The weather in Bangalore is 24°C and cloudy.
```

---

# API Testing

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

Test queries like:

```text
What is the weather in Bangalore?
```

or

```text
What is the current time in Delhi?
```

---

# Why This Project is Important

This project demonstrates core GenAI concepts:

- MCP
- Tool Calling
- AI Agents
- Function Calling
- Agentic AI
- AI orchestration
- LLM + external systems integration

---

# Future Improvements

This project can be extended with:

## RAG

- ChromaDB
- FAISS
- Pinecone

---

## Memory

- Redis
- PostgreSQL
- Vector memory

---

## Multi-Agent Systems

- LangGraph
- CrewAI
- AutoGen

---

## Real APIs

- Weather APIs
- Search APIs
- Finance APIs
- Maps APIs

---

# Production-Level Features

| Feature | Benefit |
|---|---|
| Docker | Deployment |
| JWT Authentication | Security |
| Redis | Memory |
| Kubernetes | Scaling |
| LangSmith | Observability |
| Celery | Async Tasks |

---

# Deployment Platforms

Deploy on:

- Render
- Railway
- AWS
- Azure
- Google Cloud

---

# Learning Outcomes

After building this project you will understand:

- MCP Architecture
- Tool Calling
- Agentic AI
- Groq LLM Integration
- AI Orchestration
- FastAPI Backend
- Function Calling
- Production AI Systems

---

# Official Documentation

## Groq

https://console.groq.com/docs/overview

---

## FastAPI

https://fastapi.tiangolo.com

---

## MCP

https://modelcontextprotocol.io/introduction

---

# Conclusion

This project provides a complete beginner-to-intermediate understanding of:

- MCP
- Groq
- Tool Calling
- AI Agents
- AI orchestration systems

It serves as a strong foundation for building production-grade AI applications.