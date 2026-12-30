# Module 02: Develop a Text Analysis Agent with Azure AI Foundry

This directory contains learning materials and sample code for developing an AI agent that integrates Azure AI Language in Foundry Tools using the Model Context Protocol (MCP). The lab demonstrates how to create a Microsoft Foundry project, set up an AI agent (Text-Analysis-Agent), connect Azure AI Language tools, and build a Python client application to interact with the agent for advanced text analysis tasks like entity extraction, sentiment analysis, and PII detection.

---

## File Structure

```text
02-mcp-text-agent/
├── src/
│   ├── .env
│   ├── .env.example
│   └── text-agent.py
├── azure_instructions.pdf      # Official lab instructions
├── README.md                   # Lab documentation and guide
└── screenshots.ipynb           # Notebook for screenshots and notes
```

---

## Important: Region Selection

⚠️ **Pay special attention to the Azure region when creating your Foundry project.**

Some Azure AI Language capabilities are not available in all Azure regions. Selecting an unsupported region may result in API errors during execution, even when the code and configuration are correct.

Recommended regions for Azure AI Language workloads include https://learn.microsoft.com/en-us/azure/ai-services/language-service/concepts/regional-support

---

## Setup & Configuration

1. **Configure Environment Variables:**

   Copy the example environment file to create your active `.env` file:

   ```bash
   cp .env.example .env
   ```
   Open `.env`, update the configuration values, and save the file (`Ctrl+S`).

---

## Quick Start

1. **Configure Environment:** Ensure your `.env` file is populated with your Azure AI Foundry project endpoint and model deployment name.
2. **Run the Text Agent Application:**
   ```bash
   az login
   ```
   ```bash
   uv run text-agent.py
   ```

---

## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.