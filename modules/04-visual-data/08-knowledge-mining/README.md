# Module 08: Create a Knowledge Mining Solution

This directory contains learning materials and instructions for using Azure AI Search to build a knowledge mining solution that indexes a set of travel brochure documents. The indexing process uses AI skills to extract key information from the documents, and you’ll create a Python client application to search the index.

---

## File Structure

```text
08-knowledge-mining/
├── src/
├── .env
├── .env.example
├── documents.zip
├── search-app.py
├── azure_instructions.pdf
├── README.md
└── screenshots.ipynb
```

---

## Important: Setup and COnfiguration Notes

Template Copies: For any configuration or setup files ending in .example (such as .env.example or setup.example.sh), you must create an active copy without the .example extension (e.g., .env or setup.sh) and populate it with your actual resource values before running scripts or applications.


---

## Setup & Configuration

1. Create Azure Resources

   The solution requires multiple resources in your Azure subscription, all created in the same region:

- Create an Azure AI Search Resource:Navigate to the Azure portal at https://portal.azure.com and sign in.   

- Select ＋Create a resource, search for Azure AI Search, and create a resource.
   - ⚠️ Important: Select an appropriate region that fully supports cognitive skill enrichments—East US is recommended, as choosing certain other regions may result in features like "Extract phrases" or entity extraction options failing to appear during setup.

- Create a Storage Account


2. **Configure Environment Variables and setup.sh:**

   Copy the example environment file to create your active `.env` file:

   ```bash
   cp .env.example .env
   ```
   Open `.env`, update the configuration values, and save the file (`Ctrl+S`).


---

## Quick Start

1. Upload Documents

   - Download and extract documents.zip.   

   - In your storage account, create a private blob container named documents and upload the .pdf files.   

2. Create an Indexer

   - In your Azure AI Search resource, select Import data.   

   - Choose Azure Blob Storage and select your documents container.   

   - On Apply AI enrichments:Select Extract phrases.   

   - Select Extract entities (ensure only Persons and Locations are checked).   

   - Select Extract text from images (ensure Generate tags and Categorize content are checked).   

   - Choose the free Foundry Tools resource.   

   - On Preview mappings, verify index field mappings (such as title, locations, persons, and keyPhrases).   

   -  On Advanced settings, enable the semantic ranker and set the schedule to Once.   

   -  Name the objects prefix margies-index and click Create. Wait for the indexer status to show Success.  


3. Search via Search Explorer

   - Open Search explorer on your Search resource overview page.   

   - Run query * or test parameters like "select": "title,locations" in JSON view.   

4. Run the Search App
      ```python
      uv run search-app.py
      ```

---

## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.