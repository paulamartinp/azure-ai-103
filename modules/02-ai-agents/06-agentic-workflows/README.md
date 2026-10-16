# Module 06: Agentic Workflows in Microsoft Foundry

This directory contains learning labs and implementation scripts for building, testing, and invoking multi-agent workflows in Microsoft AI Foundry to automate customer support ticket triage and resolution.

---

## File Structure

```text
06-agentic-workflows/
├── src/
│   ├── .env                # Local configuration for Azure endpoint & deployment
│   ├── .env.example        # Template for environment variables
│   └── workflow.py         # Python script to invoke the Foundry workflow remotely
├── azure_instructions.pdf  # Reference documentation for the lab exercises
├── README.md               # Lab documentation and guide
└── screenshots.ipynb       # Notebook for capturing lab progression and screenshots[cite: 1]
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
2. **Run the Workflow Script after you created the flow in Foundry Portal (follow `azure_instructions.pdf`)**
   ```bash
   az login
   ```
   ```bash
   uv run workflow.py
   ```


## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.