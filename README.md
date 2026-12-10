
# LangGraph Chatbot

A conversational AI chatbot built with **Python, LangChain, and LangGraph**, exploring how graph-based workflows can manage conversation state and orchestrate LLM-powered applications.

The project focuses on understanding the building blocks of modern AI agents, including graph nodes, edges, shared state, and structured execution flows.

## Overview

Traditional chatbot implementations often rely on a simple sequence of function calls. LangGraph provides a graph-based approach in which each node performs a specific task and edges determine how execution proceeds.

This project explores that approach through a chatbot workflow, providing a foundation for building more advanced AI applications.

## Features

- **Graph-Based Workflow** — Organizes chatbot execution using LangGraph.
- **State Management** — Structures information shared between workflow steps.
- **Modular Architecture** — Separates individual processing steps into reusable components.
- **LLM Integration** — Connects conversational logic with a language model.
- **Extensible Design** — Provides a foundation for adding tools, memory, and more complex agentic workflows.

> Features such as persistent memory, streaming, and tool calling depend on their implementation in the project.

## How LangGraph Works

A typical graph-based chatbot follows this execution pattern:

```mermaid
flowchart TD
    A([User Input]) --> B[Initialize State]
    B --> C[Chatbot Node]
    C --> D[Update State]
    D --> E([Return Response])
```

### Core Concepts

| Concept | Purpose |
|---|---|
| State | Holds information shared across graph nodes. |
| Nodes | Functions that process input and update state. |
| Edges | Define the execution flow between nodes. |
| StateGraph | Defines the graph structure and workflow. |
| Checkpointing | Saves graph state to support recovery and resuming execution when configured. |

## Tech Stack

- **Language:** Python
- **Workflow Orchestration:** LangGraph
- **LLM Framework:** LangChain, where used
- **Model Provider:** Depends on the configured LLM integration

## Getting Started

### Prerequisites

- Python 3.10 or a compatible version supported by your dependencies
- Git
- An API key for the configured language model provider, if required

### 1. Clone the Repository

```bash
git clone https://github.com/RajeshPhulwaria006/chatbot_langgraph.git
cd chatbot_langgraph
```

### 2. Create a Virtual Environment

**Windows — PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
uv sync
```

Otherwise, install the dependencies specified by the project configuration.

### 4. Configure Environment Variables

Create a `.env` file in the project root if your implementation requires API credentials.

For example, if you use OpenAI:

```env
GROQ_API_KEY=your_api_key_here
```

Use the environment variable expected by your configured model provider. Never commit API keys or other secrets to Git.

### 5. Run the Application

Run the project's actual entry-point script, for example:

```bash
streamlit run main.py
```


## Example Interaction

```text
User: Explain what LangGraph does.

Assistant: LangGraph is a framework for building
stateful, graph-based workflows for AI applications.
It allows developers to define nodes, control execution,
and manage state across multiple steps.
```

*Illustrative example of a possible chatbot interaction.*

## Learning Objectives

This project provides a practical starting point for exploring:

- Building LLM-powered conversational applications
- Defining graph nodes and edges
- Managing shared state between workflow steps
- Understanding graph execution and control flow
- Extending chatbot workflows with tools and memory
- Exploring checkpointing and persistent conversation state

## Future Improvements

Potential extensions include:

- [ ] Persistent conversation history using a checkpointer
- [ ] Multiple conversation threads
- [ ] Tool calling and conditional routing
- [ ] Streaming model responses
- [ ] Human-in-the-loop interactions
- [ ] LangSmith tracing and debugging
- [ ] Retrieval-Augmented Generation (RAG)

These are possible enhancements, not claims about existing functionality.

## Resources

- [LangGraph Documentation](https://docs.langchain.com/oss/python/langgraph/overview)
- [LangChain Documentation](https://docs.langchain.com/oss/python/langchain/overview)
- [LangGraph Tutorials](https://docs.langchain.com/oss/python/langgraph/quickstart)

## Author

**Rajesh Phulwaria**

- GitHub: [@RajeshPhulwaria006](https://github.com/RajeshPhulwaria006)
- LinkedIn: [Connect on LinkedIn](https://www.linkedin.com/in/rajesh-phulwaria-b61093315/)

---

If you find this project useful for learning graph-based AI workflows, consider giving the repository a ⭐.
