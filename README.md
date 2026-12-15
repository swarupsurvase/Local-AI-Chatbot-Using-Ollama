# Simple Qwen3:4B Ollama Chatbot

A beginner-friendly terminal chatbot using the Qwen3:4B model through Ollama.

## Files

- `chatbot.py` - main chat loop and simple conversation memory
- `providers.py` - sends requests to Ollama
- `config.py` - reads settings from `.env`
- `.env.example` - example settings
- `requirements.txt` - Python packages

## Run on Windows / VS Code

1. Install Ollama from https://ollama.com/download/windows
2. Open a new PowerShell terminal and check:

   ```powershell
   ollama --version
   ```

3. Download Qwen3:4B:

   ```powershell
   ollama pull qwen3:4b
   ```

4. Check the model is installed:

   ```powershell
   ollama list
   ```

5. Open this project folder in VS Code. Create a virtual environment:

   ```powershell
   py -m venv myenv
   .\myenv\Scripts\Activate.ps1
   ```

6. Install Python dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

7. Create `.env` from the example:

   ```powershell
   Copy-Item .env.example .env
   ```

8. Start the chatbot:

   ```powershell
   python chatbot.py
   ```

Type `exit` to quit.

## Notes

- Ollama must be installed and running.
- The model is downloaded once; subsequent local runs do not need an internet connection.
- Conversation history lasts only while this chatbot process is running.




## Screenshots

### Chatbot Interface
![Local AI Chatbot](screenshots/chatbot-demo.png)
- If Qwen3:4B is slow on your computer, close other applications. You can try a smaller model, but this project is configured for `qwen3:4b`.
- No OpenAI API key or OpenAI package is needed.
