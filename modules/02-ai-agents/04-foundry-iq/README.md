# Module 04: Integrate Agent with Foundry IQ

This directory contains learning labs and implementation scripts for creating and integrating enterprise AI agents with Microsoft Foundry IQ and managing secure external tool execution via Model Context Protocol (MCP) approvals.

---

## File Structure

```text
04-foundry-iq/
├── src/
│   ├── .env                # Local configuration for Azure endpoint & agent name
│   ├── .env.example        # Template for environment variables
│   ├── agent_client.py     # Python application implementing SDK chat & MCP approvals
│   └── data/               # Contoso product sample PDF files
├── azure_instructions.pdf  # Reference documentation for the lab exercises
├── README.md               # Lab documentation and guide
└── screenshots.ipynb       # Notebook for capturing lab progression and screenshots
```

---


## Setup & Configuration

1.  **Create a Foundry Project & Agent::**

    Open the Microsoft Foundry portal, ensure the New Foundry toggle is active, and create a new project.

    Create an agent (e.g., product-expert-agent) configured with a default model like gpt-5.

    Connect Foundry IQ to an Azure AI Search service and upload the sample Contoso product PDFs stored in Azure Blob Storage.


2. **Configure Tool Approvals in VS Code:**:

   Install the Foundry Toolkit extension in Visual Studio Code.

   Open your project, select your agent in the Agent Builder, and configure the knowledge base tool (kb-knowledgebase...) to Never auto-approve tools to enforce security approval gates.

3. **Configure Environment Variables:**

   Copy the example environment file to create your active `.env` file:

   ```bash
   cp .env.example .env
   ```
   Open `.env`, update the configuration values, and save the file (`Ctrl+S`).

   
## Quick Start

1. **Configure Environment:** Ensure your `.env` file is populated with your Azure AI Foundry project endpoint and model deployment name.
2. **Run the Application:**
   ```bash
   az login
   ```
   ```bash
   uv run agent_client.py
   ```

## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete Resource Group: Open the Azure Portal, navigate to the resource group containing your Foundry and AI Search resources, and select Delete resource group.