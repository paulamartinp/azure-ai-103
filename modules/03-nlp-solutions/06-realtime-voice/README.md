# Module 06: Develop AI Language and Speech solutions on Azure

This directory contains learning materials and sample code for creating a real-time voice-based agent using the Voice Live capability of Azure Speech in Microsoft Foundry. The lab demonstrates how to configure an agent with speech recognition and synthesis capabilities, test them interactively in the Foundry playground, and build a Python client application to manage conversation sessions.

---

## File Structure

```text
06-voice-live/
├── src/
│    ├── .env
│    ├── requirements.txt
│    └── chat-client.py
└── README.md
```

---

## Important: Setup and COnfiguration Notes
- Audio Hardware Tip: The client application works best when using a headset. Using built-in speakers risks the agent hearing its own responses and processing them as new user input.

---

## Setup & Configuration

1. Create Microsoft Foundry Project: Open Microsoft Foundry, enable the New Foundry option if needed, and create a new project specifying your Foundry resource, subscription, and resource group.

2. Create Agent: On the Build page, create a new agent named chat-agent using a gpt-5 model. Assign it the following instructions:
   ```text
   You are an AI assistant that helps people find information about AI and related topics. You answer questions concisely and precisely.
   ```

3. Configure Azure Speech Voice Live: Enable Voice mode in the agent configuration pane under the model selection list. Review and customize the voice settings as desired.

4. **Configure Environment Variables:**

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
3. Run the Client Application:
   ```bash
   uv run chat-client.py
   ```

---

## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.