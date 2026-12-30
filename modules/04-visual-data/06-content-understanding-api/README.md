# Module 06: Develop a Content Understanding client application

This directory contains learning materials and sample code for developing an automated information extraction client using the Azure Content Understanding Python SDK. The lab guides you through configuring model deployments, defining a custom business card schema, creating an analyzer programmatically, and building a client application to parse contact details from scanned business cards.

---

## File Structure

```text
├── 05-multimodal-content-understanding/
├── src/
|   ├── biz-card.json
|   ├── biz-card-1.png
|   ├── biz-card-2.png
|   ├── create-analyzer.py
|   ├── read-card.py
|   ├── .env
|   └── .env.example
├── screenshots.ipynb
└── README.md
```

---

## Important: Setup and COnfiguration Notes
- Regional Availability: Azure Content Understanding is available in selected regions (such as East US, North Europe, Sweden Central, West US, and others). Make sure to create your Foundry project in a supported region.

- Endpoint Format: Ensure your .env file points to the Content Understanding resource endpoint `https://{your_foundry_resource}.services.ai.azure.com/`, not the project endpoint or Azure OpenAI endpoint.


---

## Setup & Configuration

1. Create Microsoft Foundry Resource and Project:

   - Open the Microsoft Foundry portal at https://ai.azure.com and sign in.

   - Ensure the New Foundry toggle is enabled.

   - Create a new project specifying a valid project name, supported region, your Azure subscription, and resource group.


2. Set Up Content Understanding Studio:

   - Open Content Understanding Studio at https://contentunderstanding.ai.azure.com.

   - Link your Foundry resource and ensure that autodeployment for required models (GPT-4.1, GPT-4.1-mini, and text-embedding-3-large) is enabled.


3. **Configure Environment Variables:**

   Copy the example environment file to create your active `.env` file:

   ```bash
   cp .env.example .env
   ```
   Open `.env`, update the configuration values, and save the file (`Ctrl+S`).


---

## Quick Start

1. Create an Analyzer with the Python SDK:

   Review biz-card.json to inspect the custom schema defining fields to extract (Company, Name, Title, Email, Phone).

   Run the creation script to deploy the analyzer using the Python SDK (begin_create_analyzer):

   ```python
   uv run create-analyzer.py
   ```

2. Analyze Content Using the Python SDK:

   - Run the client application to analyze a business card image (begin_analyze_binary):

      ```python
      uv run read-card.py biz-card-1.png
      ```

      ```python
      uv run read-card.py biz-card-2.png
      ```

   - View the printed extracted fields or inspect the full JSON response saved to results.json:

      ```powershell
      Get-Content results.json
      ```

---

## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.