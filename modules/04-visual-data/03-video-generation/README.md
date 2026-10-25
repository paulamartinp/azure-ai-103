# Module 03: Generate Video with Sora in Microsoft Foundry

This module covers exploring video generation capabilities using the Sora model in Microsoft Foundry and building a Python client application that handles text-to-video generation, status polling, video remixing, and image-to-video workflows.

> Sora 2 Availability & Quota: Sora 2 might be unavailable for new deployments in certain regions or restricted depending on your subscription type. Free or trial accounts typically cannot deploy video generation models without specific access registration.

---

## File Structure

```text
02-image-generation/
03-video-generation/
├── src/
│   ├── .env
│   ├── .env.example
│   ├── video-app.py
│   └── reference.png
└── README.md
```

---

## Important: Setup and COnfiguration Notes
- Endpoint Format: The endpoint used for Azure OpenAI in this lab follows the OpenAI-compatible format: `https://{foundry-resource-name}.openai.azure.com/openai/v1`. Be sure to use this rather than the general project endpoint.

- Sora 2 Availability & Quota: Sora 2 might be unavailable for new deployments in certain regions or restricted depending on your subscription type. Free or trial accounts typically cannot deploy video generation models without specific access registration.

- Cost Consideration: While the complete client code (video-app.py) is provided and fully structured, deploying video generation models and running inference using paid subscription credits can result in high costs. Keep this in mind if you enable paid tiers to test the model.

---

## Setup & Configuration

1. Create Microsoft Foundry Project: Open the Microsoft Foundry portal, enable the New Foundry option if needed, and create a new project specifying your Foundry resource, subscription, and resource group.

2. Deploy Model: Search for and deploy a video-generation model (such as Sora-2) from the model catalog (subject to regional quotas and subscription access).

3. **Configure Environment Variables:**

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
   uv run video-app.py
   ```
    - The application will sequentially generate a video from text, poll for completion status, download the file, remix it with a new color palette, and generate a new video using reference.png as a starting frame.


   
---

## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.