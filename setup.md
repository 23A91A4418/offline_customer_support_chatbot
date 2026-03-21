# Setup Instructions

Follow these steps to set up and run the evaluation on your local machine.

## Prerequisites
1. Download and install Ollama from [ollama.com](https://ollama.com/)
2. Verify installation by running:
   ```bash
   ollama --version
   ```
3. Pull the Llama 3.2 (3B) model:
   ```bash
   ollama pull llama3.2:3b
   ```

## Running the Chatbot Evaluation
1. Clone or download this project.
2. In the project directory, install the required python packages:
   ```bash
   pip install requests
   ```
3. Ensure your Ollama server is running locally on port 11434 (it runs automatically on macOS/Windows, or check `systemctl --user status ollama` on Linux).
4. Run the Python script:
   ```bash
   python chatbot.py
   ```
5. The model responses will be saved to `eval/results.md` automatically.
