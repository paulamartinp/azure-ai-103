# Module 05: Develop AI-powered information extraction solutions in Azure

This directory contains learning materials for developing AI-powered information extraction solutions using Azure Content Understanding in Microsoft AI Foundry. The lab guides you through leveraging both prebuilt models and custom analyzers to extract structured data from diverse multimodal content types, including invoices, presentation slides, audio voicemails, and video conference recordings.

---

## File Structure

```text
├── 05-multimodal-content-understanding/
├── src/
│   ├── invoice-1234.pdf
│   ├── invoice-1235.pdf
│   ├── slide-1.jpg
│   ├── slide-2.jpg
│   ├── call-1.mp3
│   ├── call-2.mp3
│   ├── meeting-1.mp4
│   └── meeting-2.mp4
├── screenshots.ipynb
└── README.md
```

---

## Important: Setup and COnfiguration Notes
- Regional Availability: Azure Content Understanding is available in selected regions (such as East US, North Europe, Sweden Central, West US, and others). Make sure to create your Foundry project in a supported region.

---

## Setup & Configuration

1. Create Microsoft Foundry Resource and Project:

   - Open the Microsoft Foundry portal at https://ai.azure.com and sign in.

   - Ensure the New Foundry toggle is enabled.

   - Create a new project specifying a valid project name, supported region, your Azure subscription, and resource group.


2. Create Azure Storage Account:

   - In the Azure portal, create a new Azure Blob Storage account in the same resource group and region as your Foundry resource (Standard performance, LRS redundancy).

3. Set Up Content Understanding Studio:

   - Open Content Understanding Studio at https://contentunderstanding.ai.azure.com.

   - Link your Foundry resource and ensure that autodeployment for required models (GPT-4.1, GPT-4.1-mini, and text-embedding-3-large) is enabled.


---

## Quick Start

1. Try Prebuilt Analyzers in Microsoft Foundry
   - Navigate to Build > Services > Playgrounds in the Microsoft Foundry portal.

   - Test prebuilt models like Content Understanding - Document Layout Analyzer or OCR/Read by uploading sample files (e.g., invoice-1234.pdf) to review extracted text, tables, and structures.

2. Build Custom Analyzers for Multimodal Content

   - Invoice Documents: Create an Invoice analysis project using the Invoice template, customize schema fields (e.g., TotalQuantity), and build invoiceanalyzer. Test with invoice-1235.pdf.

   - Slide Images: Create a Slide analysis project using the Image analysis template to extract titles, summaries, chart counts, and nested object lists (QuarterlyRevenue, ProductCategories), then build slideanalyzer. Test with slide-2.jpg.

   - Voicemail Audio: Create a Voicemail analysis project using the Audio analysis template to extract callers, summaries, requested actions, callbacks, and alternative contacts, then build voicemailanalyzer. Test with call-2.mp3.

   - Conference Call Video: Create a Conference call video analysis project using the Video analysis template to extract meeting summaries, participant counts, names, shared slides, and assigned action tasks, then build meetinganalyzer. Test with meeting-2.mp4.

   
---

## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.