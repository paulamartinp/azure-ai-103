# Module 07: Develop AI Language and Speech Solutions on Azure

This directory contains learning materials and sample code for building text and speech translation applications using Azure Translator and Azure Speech tools in Microsoft Foundry. The lab demonstrates how to use the Azure Translator client library and Azure AI Speech SDK with Entra ID authentication (DefaultAzureCredential) to translate text across languages and recognize/synthesize spoken translations.

---

## File Structure

```text
07-translation/
├── src/
│    ├── .env
│    ├── translate-text.py
│    └── translate-speech.py
└── README.md
```

---

## Important: Setup and COnfiguration Notes
- Endpoint Format: The endpoint used for both Azure Translator and Azure Speech tools follows the Cognitive Services format: `https://{foundry-resource-name}[.cognitiveservices.azure.com/](https://.cognitiveservices.azure.com/)`. The Foundry resource name typically takes the form {project_name}-resource.

---

## Setup & Configuration

1. Create Microsoft Foundry Project: Open the Microsoft Foundry portal, enable the New Foundry option if needed, and create a new project specifying your Foundry resource (e.g., {project_name}-resource), subscription, and resource group.

2. Explore Azure Translator: In the Foundry portal, navigate to the Models page, select the AI services tab, and open the Azure Translator - Text translation playground to test translations interactively and note your endpoint from the Code tab.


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
3. Run the Text Translation:
   ```bash
   uv run translate-text.py
   ```
   *Follow the prompts to select a target language code, enter text to translate, and type quit to exit.*

4. Run the Speech Translation & Synthesis:
   ```bash
   uv run translate-speech.py
   ```
   *Speak into your microphone to translate spoken English into French, Spanish, and Hindi with synthesized audio output*
   
---

## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.