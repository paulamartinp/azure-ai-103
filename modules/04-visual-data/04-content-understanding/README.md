# Module 04: Analyze Images with Azure Content Understanding

This directory contains learning materials and sample code for analyzing unstructured image content using Azure Content Understanding in Microsoft AI Foundry. The lab demonstrates how to configure an image analyzer with a custom schema, deploy required models, and implement an interactive Python client application that authenticates via Microsoft Entra ID (DefaultAzureCredential) to extract structured descriptions and tags.   

---

## File Structure

```text
02-image-generation/
03-video-generation/
├── src/
│   ├── images/
│   ├── .env
│   ├── .env.example
│   └── analyze-image.py
└── README.md
```

---

## Important: Setup and COnfiguration Notes
- Endpoint Format: Ensure your .env file points to the Content Understanding resource endpoint `https://{your_foundry_resource}.services.ai.azure.com/`, not the project endpoint or Azure OpenAI endpoint.

---

## Setup & Configuration

1. Create Microsoft Foundry Project: Open the Microsoft Foundry portal, enable the New Foundry option, and create a new project.   

2. Create Azure Storage Account: Create a new storage account in the same resource group as your Foundry project to manage content assets.   

3. Create Image Analyzer:
   - Navigate to Content Understanding Studio and link your Foundry resource.   

   - Create a new project with a custom schema extracting Description (String) and Tags (List of Strings).   

   - Upload sample images, run analysis, and build/publish your custom analyzer. 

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
   uv run analyze-image.py
   ```
    - When prompted, enter a number corresponding to available images 1, 2, or 3 to extract structured descriptions and tags. Enter any other value to exit

   
---

## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.