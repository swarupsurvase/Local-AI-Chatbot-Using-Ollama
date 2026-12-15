# Local AI Chatbot Using Ollama

A lightweight Python-based chatbot powered by **Ollama** and the **Qwen3:4b** language model. It allows users to interact with an AI assistant directly through the terminal while running the model locally on their computer.

## Features

- Runs AI locally using Ollama.
- Powered by the Qwen3:4b model.
- Interactive command-line interface.
- Supports continuous conversations.
- Exit using `exit` or `stop`.

## Tech Stack

- **Python** – Application development
- **Ollama** – Local AI model runtime
- **Qwen3:4b** – Language model
- **python-dotenv** – Environment configuration

## Project Structure

```text
local-ai-chatbot-ollama/
├── chatbot.py
├── config.py
├── providers.py
├── .env.example
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/local-ai-chatbot-ollama.git
cd local-ai-chatbot-ollama
```

### 2. Install Ollama

Download and install Ollama from the official website:

[https://ollama.com/](https://ollama.com/)

### 3. Download the Qwen3:4b Model

```bash
ollama pull qwen3:4b
```

### 4. Configure Environment Variables

Create a `.env` file in the project directory:

```env
SYSTEM_PROMPT=You are a helpful AI assistant.
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=qwen3:4b
```

### 5. Run the Chatbot

```bash
python chatbot.py
```

## Example Output

```text
================================
        OLLAMA AI CHATBOT
================================

Model: qwen3:4b

You: What is Artificial Intelligence?

Assistant: AI is a branch of computer science
that focuses on creating intelligent systems.

You: exit

Goodbye!
```

*Example output is for demonstration purposes.*

## Future Improvements

- Streamlit-based web interface.
- Conversation history using PostgreSQL.
- Document-based question answering.
- REST API using Flask or FastAPI.

## Author

**SwarupSurvase**

B.Tech – Computer Science and Engineering (Artificial Intelligence)

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
