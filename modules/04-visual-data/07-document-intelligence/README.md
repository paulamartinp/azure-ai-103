# Module 07: Extract Data with Azure Document Intelligence

This directory contains learning materials and sample code for extracting information from documents using Azure Document Intelligence. The lab guides you through using prebuilt models, testing the multilingual Read model, and training/testing custom extraction models using both the Document Intelligence Studio and the Python SDK.

---

## File Structure

```text
├── prebuilt/
│   └── Python/
│       ├── .env
│       ├── .env.example
│       ├── document-analysis.py
│       └── requirements.txt
└── custom/
    ├── setup.sh
    └── Python/
        ├── .env
        ├── .env.example
        ├── test-model.py
        └── requirements.txt
```

---

## Important: Setup and COnfiguration Notes

Template Copies: For any configuration or setup files ending in .example (such as .env.example or setup.example.sh), you must create an active copy without the .example extension (e.g., .env or setup.sh) and populate it with your actual resource values before running scripts or applications.


---

## Setup & Configuration

1. Create Document Intelligence Resource:

   - Navigate to Document Intelligence Studio at https://contentunderstanding.ai.azure.com/documentintelligence/studio and sign in.

   - Open Settings (⚙), go to the Resource tab, and create a new resource with your subscription, resource group, unique name, and pricing tier (Free F0 or Standard S0).

2. **Configure Environment Variables and setup.sh:**

   Copy the example environment file to create your active `.env` file:

   ```bash
   cp .env.example .env
   ```
   Open `.env`, update the configuration values, and save the file (`Ctrl+S`).


---

## Quick Start

1. Use the Read Model in the Portal

   - Open Document Intelligence Studio and select the Read tile under Document analysis.

   - Select read-german.pdf, enable Language detection under Analyze options, and run the analysis to review extracted text and detected language codes in the JSON results.

2. Analyze an Invoice with Prebuilt Models (Python SDK)

   - Implement and execute the invoice analysis script (document-analysis.py) using the prebuilt-invoice model to extract vendor names, customer names, and invoice totals with confidence scores.

      ```python
      uv run document-analysis.py
      ``` 

3. Train and Test a Custom Model

   - Prepare Training Data: Navigate to src/custom, make a copy of your setup template (e.g., setup.example.sh to setup.sh), update your subscription ID, resource group, and location variables, and execute the script via Bash to create the storage account and upload sample forms.

   - Train in Studio: Open https://documentintelligence.ai.azure.com/studio, create a custom extraction project linked to your storage account (sampleforms container), and train a template-build model.

   - Test with Python SDK: Navigate to custom/Python, copy .env.example to .env, update it with your endpoint, key, and custom Model ID, install requirements, and run the test script:

      ```python
      uv run test-model.py
      ```

---

## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.