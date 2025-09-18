# 🤖 AI Assistant with Tools

A local AI assistant powered by Ollama and LangChain that can perform calculations, greet users, and provide current time information.

## Features

- **Local AI Model**: Uses Ollama with Llama 3.2 (no API costs)
- **Tool Integration**: Calculator, greetings, and time tools
- **Interactive Chat**: Command-line interface for conversations
- **Error Handling**: Graceful error handling and interruption support

## Prerequisites

- Python 3.8+
- [Ollama](https://ollama.com/) installed and running
- [uv](https://docs.astral.sh/uv/) package manager

## Installation

1. **Install Ollama** (if not already installed):
   ```bash
   # macOS
   brew install ollama
   
   # Or download from https://ollama.com/download
   ```

2. **Start Ollama service**:
   ```bash
   ollama serve
   ```

3. **Pull the Llama 3.2 model**:
   ```bash
   ollama pull llama3.2
   ```

4. **Install Python dependencies**:
   ```bash
   uv add langchain-ollama langchain langgraph
   ```

## Usage

1. **Run the assistant**:
   ```bash
   uv run main.py
   ```

2. **Available commands**:
   - **Calculator**: "Calculate 15 * 8", "What's 100 divided by 4?"
   - **Greetings**: "Say hello to John", "Greet Sarah"
   - **Time**: "What time is it?", "Current date and time"
   - **General chat**: Ask any questions about topics like AWS, programming, etc.
   - **Exit**: Type "quit" to exit

## Example Interactions

```
🤖 AI Assistant with Tools
Available tools: calculator, greetings, time
Type 'quit' to exit.

You: Calculate 15 * 8
Assistant: The result of 15*8 is 120

You: What time is it?
Assistant: Current time: 2025-09-18 15:45:30

You: Say hello to Alice
Assistant: Hello Alice! Nice to meet you.

You: Tell me about Python
Assistant: Python is a high-level programming language...
```

## Project Structure

```
project1/
├── main.py          # Main application file
├── README.md        # This file
└── pyproject.toml   # UV project configuration
```

## Tools Available

| Tool | Description | Example Usage |
|------|-------------|---------------|
| `calculator` | Evaluates math expressions | "Calculate 2+2*3" |
| `say_hello` | Greets users by name | "Say hello to Bob" |
| `get_time` | Returns current date/time | "What time is it?" |

## Troubleshooting

- **"Connection refused"**: Make sure Ollama is running (`ollama serve`)
- **"Model not found"**: Pull the model (`ollama pull llama3.2`)
- **Slow responses**: First-time model loading can take a moment

## License

MIT License