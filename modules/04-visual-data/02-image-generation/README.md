# Module 02: Generate Images with AI

This module covers using an image generation model to create images through Microsoft Foundry and the OpenAI Python SDK.

---

## File Structure

```text
02-image-generation/
├── src/
│   ├── images/
│   ├── .env
│   ├── .env.example
│   ├── image-client.py
│   └── azure_instructions.pdf
└── README.md
```

---

## Important: Setup and COnfiguration Notes
- Endpoint Format: The endpoint used for Azure OpenAI in this lab follows the OpenAI-compatible format: `https://{foundry-resource-name}.openai.azure.com/openai/v1`. Be sure to use this rather than the general project endpoint.

---

## Setup & Configuration

1. Create Microsoft Foundry Project: Open the Microsoft Foundry portal, enable the New Foundry option if needed, and create a new project specifying your Foundry resource, subscription, and resource group.

2. Model Deployment: Search for and deploy the gpt-image-2 model using default settings.   

3. Playground Testing: Test the model in the playground with prompts like "A robot eating spaghetti" before building the client app.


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
   uv run image-client.py
   ```
    - Enter prompts like "Create an image of a robot eating pizza" to generate and save .png images into an `images/` directory


   
---

## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.