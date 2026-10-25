# Module 01: Analyze Text with Azure AI Language in Foundry

This directory contains learning materials and sample code for analyzing text using **Azure AI Language in Foundry**. The lab demonstrates how to process hotel reviews and perform common Natural Language Processing (NLP) tasks such as language detection, named entity recognition (NER), and Personally Identifiable Information (PII) detection and redaction.

In this exercise, a travel agency processes customer hotel reviews submitted through its website. By leveraging Azure AI Language, the application can identify the language of each review, extract relevant entities such as locations and landmarks, and remove sensitive information before publishing the content.

---

## File Structure

```text
01-language-analysis/
├── src/
│   ├── reviews/
│   │   ├── review1.txt
│   │   ├── review2.txt
│   │   ├── review3.txt
│   │   ├── review4.txt
│   │   └── review5.txt
│   ├── .env
│   ├── .env.example
│   └── text-analysis.py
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
2. **Run the text-analysis:**
   ```bash
   az login
   ```
   ```bash
   uv run text-analysis.py
   ```

---

## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.