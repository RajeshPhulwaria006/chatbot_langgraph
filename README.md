# LangGraph Chatbot

A simple AI chatbot built with **LangGraph**, **LangChain**, and **Groq**. This project demonstrates how to create a graph-based conversational workflow with message handling and in-memory conversation state.

## Features

- Graph-based chatbot workflow using LangGraph
- LLM integration using Groq
- Conversational message handling
- In-memory checkpointing for conversation state
- Simple command-line interface
- Environment variable support for API keys

## Tech Stack

- Python
- LangGraph
- LangChain
- Groq API
- python-dotenv
- uv

## Project Structure

```text
chatbot_langgraph/
├── src/
│   └── chatbot_langgraph/
│       ├── __init__.py
│       └── workflow.py
├── main.py
├── pyproject.toml
├── uv.lock
├── .python-version
└── README.md
```

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/RajeshPhulwaria006/chatbot_langgraph.git
cd chatbot_langgraph
```

### 2. Install Dependencies

Install [uv](https://docs.astral.sh/uv/) if you haven't already, then run:

```bash
uv sync
```

### 3. Configure Environment Variables

Create a `.env` file in the project root and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your API key from [Groq Console](https://console.groq.com/).

**Never commit your API key to GitHub.**

### 4. Run the Chatbot

```bash
uv run python main.py
```

Start chatting through the terminal. To exit, type:

```text
exit
```

You can also use `quit` or `stop`.

## How It Works

The chatbot uses LangGraph's `StateGraph` to define a simple workflow:

```text
User Message
     |
     v
  Chat Node
     |
     v
  Groq LLM
     |
     v
  AI Response
```

The workflow maintains a message state and uses `MemorySaver` as an in-memory checkpointer. A thread ID is supplied when invoking the chatbot to identify the conversation thread.

## Learning Objectives

This project explores:

- Building conversational workflows with LangGraph
- Managing messages using shared graph state
- Integrating an LLM into a graph node
- Using checkpoints to manage conversational state
- Handling environment variables securely

## Future Improvements

- Add streaming responses
- Implement persistent conversation storage
- Build a web-based chat interface
- Add tool calling and conditional routing
- Improve error handling and logging

## Author

**Rajesh Phulwaria**

- GitHub: [@RajeshPhulwaria006](https://github.com/RajeshPhulwaria006)

---

*Built as a hands-on project to explore LangGraph and conversational AI.*
