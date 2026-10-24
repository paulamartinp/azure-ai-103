# Module 04: Recognize and Synthesize Speech with Azure AI Speech in Foundry

This directory contains learning materials and sample code for developing speech-enabled applications using Azure AI Speech in Foundry. The lab demonstrates how to implement a voice message assistant using both speech synthesis (text-to-speech) and speech recognition (speech-to-text) via the Azure Speech SDK for Python.

---

## File Structure

```text
04-azure-speech/
├── src/
│     ├── messages/           # Subfolder containing sample audio recordings
│     ├── .env                # Application configuration file
│     ├── .env.example        # Example environment configuration
│     ├── requirements.txt    # Python package dependencies
│     └── voice-mail.py       # Main application script
├── README.md                   # Lab documentation and guide
└── azure_instructions.pdf      # Official lab instructions (if applicable)
```

---

## Important: Region Selection

⚠️ **Pay special attention to the Azure region when creating your Foundry project.**

Region Selection: When creating your Microsoft Foundry project, select any available recommended region that supports Azure AI Speech services.

---

## Setup & Configuration

1. **Configure Environment Variables:**

   Cognitive Services Endpoint: Ensure your .env file references the correct Cognitive Services endpoint format:
   ```text
   https://{YOUR_FOUNDRY_RESOURCE}.cognitiveservices.azure.com/
   ```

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
3. Run the Voice Mail Application::
   ```bash
   uv run voice-mail.py
   ```
   App Options:

   - Option 1: Record a voice greeting using text-to-speech synthesis (en-US-Serena:DragonHDLatestNeural).

   - Option 2: Transcribe and play back existing voice messages stored in the messages subfolder.

   - Option 3: Exit the application.

---

## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.