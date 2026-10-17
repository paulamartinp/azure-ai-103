# Module 09: Connect to remote agents with A2A protocol

This directory contains learning labs and deployment scripts for developing a multi-agent solution using the Azure AI Agent Service and the Agent-to-Agent (A2A) protocol to connect remote agents that assist technical writers in preparing developer blog posts.   

---

## File Structure

```text
09-build-remote-agents-with-a2a/
├── src/
│   ├── outline_agent/
│   │   ├── agent.py
│   │   ├── agent_executor.py
│   │   └── server.py
│   ├── routing_agent/
│   │   ├── agent.py
│   │   └── server.py
│   ├── title_agent/
│   │   ├── agent.py
│   │   ├── agent_executor.py
│   │   └── server.py
│   ├── client.py
│   └── run_all.py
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
2. **Run the remote multi-agent application:**
   ```bash
   az login
   ```
   ```bash
   uv run run_all.py
   ```


## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.