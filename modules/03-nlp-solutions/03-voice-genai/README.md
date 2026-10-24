# Module 03: Develop AI Language and Speech Solutions on Azure in Foundry

This directory contains learning materials and sample code for developing generative AI speech applications using Azure AI / Microsoft Foundry. The lab demonstrates how to use advanced generative AI models for speech synthesis (text-to-speech) and speech recognition (speech-to-text) via the OpenAI SDK for Python.

---

## File Structure

```text
03-gen-ai-speech/
├── Python/
│   ├── generate-speech/
│   │   ├── .env
│   │   ├── .env.example
│   │   ├── requirements.txt
│   │   └── generate-speech.py
│   └── transcribe-speech/
│       ├── .env
│       ├── .env.example
│       ├── requirements.txt
│       └── transcribe-speech.py
└── README.md
```

---

## Important: Region Selection

⚠️ **Pay special attention to the Azure region when creating your Foundry project.**

Recommended Region: Select East US 2 (eastus2) when creating your Microsoft Foundry project to ensure model availability for gpt-4o-mini-tts and gpt-4o-mini-transcribe.   

Models Required:

- Speech Generation (Text-to-Speech): gpt-4o-mini-tts (or a supported alternative).   

- Speech Recognition (Speech-to-Text): gpt-4o-mini-transcribe (or a supported alternative).

---

## Setup & Configuration

1. **Configure Environment Variables:**

   Navigate to the respective application folder (`src/generate-speech` or `src/transcribe-speech`), copy `.env.example` to `.env`, and update the configuration values with your Azure OpenAI resource endpoint and model deployment names.

   Copy the example environment file to create your active `.env` file:

   ```bash
   cp .env.example .env
   ```
   Open `.env`, update the configuration values, and save the file (`Ctrl+S`).

---

## Quick Start

1. **Configure Environment:** Ensure your `.env` file is populated with your Azure AI Foundry project endpoint and model deployment name.
2. **Authenticate with Azure:**
   ```bash
   az login
   ```
3. Run Speech Generation:
   ```bash
   uv run generate-speech.py
   ```
4. Run Speech Transcription:
   ```bash
   uv run transcribe-speech.py
   ```

---

## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.