# Module 05: Fine-Tuning Models in Azure AI Foundry

> **Execution Note**: This module **does not involve running live fine-tuning jobs** in the cloud due to high execution times and unnecessary cloud costs (~60–90+ minutes). It is strictly an **analytical and exploratory lab** focused on inspecting the JSONL training dataset, reviewing configuration steps, and walking through the portal workflow theoretically.

## Overview

- **Dataset Exploration**: Local inspection of `travel-finetune-hotel.jsonl` to understand the Chat Completions format (`system`, `user`, and `assistant` message structures) required for supervised fine-tuning.

- **Portal Workflow Review**: Step-by-step review of fine-tuning job parameters, base model selection, and deployment settings in Azure AI Foundry.


## Project Structure

```text
05-fine-tune-model/
├── src/
│   └── travel-finetune-hotel.jsonl   # Dataset provided for local inspection and structure review
├── azure_instructions.pdf            # Step-by-step lab guidance for Azure AI Foundry
└── screenshots.ipynb                 # Visual walkthrough and portal execution proof
```