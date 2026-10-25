# Module 05: Use Azure Speech in an Agent with Foundry Tools

This directory contains learning materials and sample code for configuring the Azure Speech in Foundry Tools MCP server and connecting it to an AI agent. The lab demonstrates how to enable an agent to perform speech recognition and synthesis capabilities, test them in the Foundry playground, and build a Python client application to interact with the agent.

---

## File Structure

```text
05-speech-tool/
├── Python/
│   └── speech-client/
│       ├── .env
│       ├── requirements.txt
│       └── speech-client.py
└── README.md
```

---

## Important: Setup and COnfiguration Notes
- Azure Storage Account: The Azure Speech MCP server requires an Azure storage account (with a container named files and a generated SAS token) to save generated audio files.   

- Region Selection: Select any available recommended region when creating your Microsoft Foundry project.  

---

## Setup & Configuration

1. **Create Azure Storage & SAS Token:** Create a storage account with a files container and generate a SAS token with appropriate permissions (Read, Add, Create, Write, List).   

2. **Create Foundry Project & Agent:** Create a project in Microsoft Foundry and deploy an agent named speech-agent using a gpt-5 model with instructions to use the Azure AI Speech tool.   

3. **Connect Azure Speech MCP Server:** Connect the Azure Speech MCP Server tool in Foundry using your resource name, API key, and the storage container SAS URL.   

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
3. Run the Speech Client Application:
   ```bash
   uv run speech-client.py
   ```

---

## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.