# Module 07: Microsoft Agent Framework SDK & Custom Tools

This directory contains learning labs and deployment scripts for developing AI agents using the Azure AI Agent Service and the Microsoft Agent Framework SDK.

---

## File Structure

```text
07-ms-agent-framework/
├── src/
│ ├── .env # Local configuration for the Azure endpoint and model
│ ├── .env.example # Template for environment variables
│ ├── agent-framework.py # Main Python script that configures the agent with custom tools
│ └── data.txt # Local data file with expense logs
├── azure_instructions.pdf # Reference documentation for lab exercises
├── README.md # Lab documentation and guide
└── screenshots.ipynb # Notebook to capture lab progress and screenshots
```

---


## Setup & Configuration

1. **Configure Environment Variables:**

   Copy the example environment file to create your active `.env` file:

   ```bash
   cp .env.example .env
   ```
   Open `.env`, update the configuration values, and save the file (`Ctrl+S`).

   
## Quick Start

1. **Configure Environment:** Ensure your `.env` file is populated with your Azure AI Foundry project endpoint and model deployment name.
2. **Run the Agent Script**
   ```bash
   az login
   ```
   ```bash
   uv run agent-framework.py
   ```


## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.