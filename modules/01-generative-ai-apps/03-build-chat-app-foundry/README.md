# Module 03: Build a Chat App with Azure AI Foundry

This module demonstrates how to build and evolve a conversational AI application using the OpenAI Python SDK and Azure AI Foundry. It covers the transition from legacy chat completion models to modern Responses API flows, state management across conversation turns, streaming output, and asynchronous execution.

## Features

- **Responses API & Modern Flows**: Uses `openai_client.responses.create()` for streamlined interaction.
- **State Management**: Tracks conversation history using `previous_response_id` across turns.
- **Real-Time Streaming**: Streamed response tokens via event deltas to reduce perceived latency (`chat-app.py`).
- **Asynchronous Execution**: Leverages `AsyncOpenAI` and `azure.identity.aio` for non-blocking I/O operations (`chat-async.py`).
- **Enterprise Authentication**: Secures connections using Microsoft Entra ID (`DefaultAzureCredential`).

## Project Structure

```text
03-build-chat-app-foundry/
├── src/
│   ├── chat-app.py          # Synchronous streaming chat application
│   ├── chat-async.py        # Asynchronous chat application
│   ├── .env_example         # Environment template file
│   ├── azure_instructions.pdf
│   └── screenshots.ipynb
```

## Setup & Configuration

### 1. Copy the Environment File
Copy `.env_example` and rename it to `.env`:


  ```bash
  cp src/.env_example src/.env
  ```

### 2. Configure Environment Variables
Open `src/.env` and fill in your Azure OpenAI credentials:
```bash
AZURE_OPENAI_ENDPOINT=...
MODEL_DEPLOYMENT=...
```
Do `Ctrl+S` to save the changes.

### 3. Authenticate with Azure
Ensure you are logged into your Azure CLI session:
```bash
az login
```

### 4. Run the application
* Synchronous Streaming Chat:

    ```bash
    uv run <path/to/module>/src/chat-app.py
    ```

    Try the prompt
    ```text
    Tell me about the ELIZA chatbot
    ```

    Enter the following to continue the conversation

    ```text
    How does it compare to modern LLMs?
    ```

* Asynchronous Chat:

    ```bash
    uv run <path/to/module>/src/chat-async.py
    ```

    Try the prompt
    ```text
    Tell me about the Turing test.
    ```


