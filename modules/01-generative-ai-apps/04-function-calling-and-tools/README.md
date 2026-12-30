# Module 04: Function Calling and Tools (Azure AI Foundry)

This module demonstrates how to extend an Azure AI Foundry chat application using external tools with the OpenAI Python SDK. It features a travel assistant capable of performing Retrieval-Augmented Generation (RAG) over local travel brochures and querying real-time web data.

## Features

- **File Search (`file_search`)**: Automatically creates an OpenAI Vector Store and indexes PDF travel brochures located in `src/brochures/`.
- **Web Search (`web_search`)**: Integrates real-time internet searches for destination updates and travel advice.

## Project Structure

```text
04-function-calling-and-tools/
├── src/
│   ├── brochures/           # PDF documents for vector store ingestion
│   ├── .env_example         # Environment template file
│   ├── tools-app.py         # Main application script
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
```bash
uv run <path/to/file>/tools-app.py
```

Try the prompt
```text
What's happening in San Francisco next month?
```

or

```text
What hotels does Margie's Travel offer there?
```