# Module 01: Vision-Enabled Chat App

This directory contains learning materials and sample code for building a vision-enabled generative AI chat application using Microsoft Foundry and the OpenAI Python SDK. The lab demonstrates how to deploy a multimodal model (gpt-5.2), test image prompts in the Foundry playground, and implement a Python client application that accepts both web image URLs and local base64-encoded image files using Azure Entra ID authentication (DefaultAzureCredential).

---

## File Structure

```text
01-vision-app/
├── src/
│   ├── .env
│   ├── image-chat-app.py
│   ├── mago.jpeg
│   ├── orange.jpeg
│   └── mystery-fruit.jpeg
└── README.md
```

---

## Important: Setup and COnfiguration Notes
- Endpoint Format: The endpoint used for Azure OpenAI in this lab follows the OpenAI-compatible format: `https://{foundry-resource-name}.openai.azure.com/openai/v1`. Be sure to use this rather than the general project endpoint.

---

## Setup & Configuration

1. Create Microsoft Foundry Project: Open the Microsoft Foundry portal, enable the New Foundry option if needed, and create a new project specifying your Foundry resource, subscription, and resource group.

2. Deploy Model: In the Microsoft Foundry model catalog, search for and deploy the gpt-5.2 model (or alternatives like gpt-4o if regional quota limits apply) using default settings.

3. Test in Playground: Open the model playground, attach an image (e.g., mango.jpeg), and test prompting the model (e.g., "What desserts could I make with this fruit?").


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
3. Run the Application:
   ```bash
   uv run image-chat-app.py
   ```
    - Option 1 (Web URL): Uses the default web image (orange.jpeg or mango.jpeg) hosted online

    - Option 2 (Local File): Encodes and sends your local file (mystery-fruit.jpeg) using base64 data URLs


   
---

## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.