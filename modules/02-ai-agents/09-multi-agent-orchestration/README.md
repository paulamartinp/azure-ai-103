# Module 08: Multi-Agent Solution with Microsoft Agent Framework

This directory contains learning labs and deployment scripts for developing a multi-agent solution using the Azure AI Agent Service and the Microsoft Agent Framework SDK via the sequential orchestration pattern.

---

## File Structure

```text
08-multi-agent-orchestration/
├── src/
│   ├── .env                    # Local configuration for the Azure endpoint and model
│   ├── .env.example            # Template for environment variables
│   └── agents.py               # Main Python script with sequential agent orchestration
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
   uv run agents.py
   ```


## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.