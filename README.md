# Tool-Using AI Agent

A beginner-friendly Python project that demonstrates how an LLM-powered AI agent can select and use tools to complete tasks.

## What I learned and applied

In this project, I learned and implemented:

- AI agents and the basic agent workflow
- Tool/function calling
- Tool selection by an LLM
- Tool execution and returning tool outputs
- Connecting an LLM to Python functions using LangChain
- Managing API keys with environment variables

## Features

The agent has four tools:

1. **Calculator** – evaluates basic arithmetic expressions safely.
2. **Capital Finder** – looks up capitals from a small built-in sample list.
3. **Word Counter** – counts words in a sentence or paragraph.
4. **Temperature Converter** – converts Celsius to Fahrenheit.

The LLM interprets the user's request, chooses a relevant tool, receives its result, and responds in natural language.

## Project structure

```text
tool_using_ai_agent/
├── main.py
├── tools.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Requirements

- Python 3.10 or newer
- An OpenAI API key
- Internet connection

## Setup

### 1. Create and activate a virtual environment

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS/Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Configure the API key

Make a copy of `.env.example` and name it `.env`.

Add your API key:

```env
OPENAI_API_KEY=your_actual_api_key
```

Keep `.env private. Do not commit it to GitHub.

### 4. Run the agent

```bash
python main.py
```

Type `exit` to stop the application.

## Example prompts

- `Calculate 250 multiplied by 45.`
- `What is the capital of India?`
- `Count the words in: AI agents can use tools to perform tasks.`
- `Convert 30 degrees Celsius to Fahrenheit.`

## How it works

```text
User request
    |
    v
LLM-powered agent
    |
    v
Chooses a suitable tool
    |
    v
Tool executes the requested operation
    |
    v
Tool returns its result
    |
    v
Agent responds to the user
```

The LLM does not execute the Python function itself. It requests a tool call; the application executes the function and sends the result back to the agent.

## Important notes

- The capital finder uses a small offline dictionary; it is not a live search engine.
- The calculator supports basic arithmetic only.
- Tool calls may incur API usage charges.
- Model availability depends on your OpenAI API account.
- This is an educational starter project, not a production-ready autonomous system.

## Author

Likhith R.  
ISE – 5th Semester  
Don Bosco Institute of Technology, Bengaluru

**Learn • Visualize • Develop • Execute**
