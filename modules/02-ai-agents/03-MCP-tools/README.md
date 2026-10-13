# Module 03: Model Context Protocol (MCP) Tools

This directory contains learning labs and implementation scripts for extending Azure AI Foundry agents with **Model Context Protocol (MCP)** tools.

---

## File Structure

```text
03-MCP-tools/
├── src/
│   ├── .env                # Local configuration for Azure endpoint & deployment
│   ├── .env.example        # Template for environment variables
│   ├── agent.py            # Connects agent to remote MCP server (api-specs)
│   ├── client.py           # Asynchronous client launching local server via stdio
│   └── server.py           # FastMCP local server exposing inventory and sales tools
├── azure_instructions.pdf  # Reference documentation for the lab exercises
├── README.md               # Lab documentation and guide
└── screenshots.ipynb       # Notebook for capturing lab progression and screenshots
```

---


## Setup & Configuration

1.  **Deploy the Model via Foundry Toolkit:**

   - In VS Code, open the Foundry Toolkit extension and ensure your project is deployed.

   - Select Deploy a new model to open the Model Catalog.

   - Locate and select Deploy on the gpt-5 or gpt-5-mini model.

   - Click Deploy to Microsoft Foundry, wait for completion, and right-click the deployment to Copy Project Endpoint.

2. **Configure Environment Variables:**

   Copy the example environment file to create your active `.env` file:

   ```bash
   cp .env.example .env
   ```
   Open `.env`, update the configuration values, and save the file (`Ctrl+S`).

   
## Quick Start

1. **Configure Environment:** Ensure your `.env` file is populated with your Azure AI Foundry project endpoint and model deployment name.
2. **Run Remote MCP Agent:**
   ```bash
   az login
   ```
   ```bash
   uv run agent.py
   ```

3. Run Custom Local MCP Server & Client:
   ```bash
   uv run client.py
   ```

## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Model: In VS Code, refresh the Azure Resources view, expand Models, right-click your deployed model, and select Delete.

2. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.