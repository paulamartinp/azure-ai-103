# 🚀 Azure AI-103: Completed Labs & Hands-On Projects (Q4 2026)

<p align="center">
  <img src="https://img.shields.io/badge/Microsoft-Azure-0078D4?style=for-the-badge&logo=microsoft-azure&logoColor=white" alt="Azure">
  <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/UV-Package%20Manager-DE5FE9?style=for-the-badge&logo=uv&logoColor=white" alt="UV">
  <img src="https://img.shields.io/badge/AI-Agents%20%26%20Generative-orange?style=for-the-badge&logo=openai&logoColor=white" alt="AI Agents">
 
</p>

An educational repository containing the complete implementation of the **Microsoft Azure AI-103** course labs, developed during **Q4 2026**. Designed with a clear, step-by-step pedagogical focus to serve as a practical guide and reference for developers, students, and cloud enthusiasts exploring Generative AI and Agentic workflows on Azure.

---

## 📂 Repository Structure

The project is organized by technical modules following the official curriculum:

```text
azure-ai-103/
├── .venv/
├── docs/                      # Theoretical notes, study guides, and extra documentation
├── modules/
│   ├── 01-generative-ai-apps/
│   ├── 02-ai-agents/          # Foundry dev, MCP tools, agentic workflows, multi-agent, etc.
│   ├── 03-nlp-solutions/
│   └── 04-visual-data/
├── .gitignore
├── LICENSE
├── pyproject.toml
├── README.md
└── uv.lock
```

Each module includes:

📄 Detailed instructions focused on deployment and setup within Azure.

💻 Fully completed, working source code (written in Python and managed using uv).

📸 Screenshots documenting the portal configuration step-by-step alongside execution outputs.


## 🎯 Exam Information & Certification Details

If you are using this repository to prepare for the official certification, here is an overview of the exam structure, domains, and pricing:

| Exam Detail | Description / Specification |
| :--- | :--- |
| **Exam Code** | **Azure AI-103** (Designing and Implementing Microsoft Azure AI Solutions & Agentic Workflows) |
| **Standard Price** | **$165 USD** *(pricing may vary depending on your country, regional taxes, and local currency conversions)* |
| **Exam Format** | Multiple-choice questions, case studies, performance-based labs, and architectural design scenarios. |

### 📊 Skills Measured (Exam Parts & Weighting)

The exam covers four core functional groups:

1. **Plan and Manage Azure AI Services (20–25%)**
   * Provision, secure, and monitor Azure AI multi-service and specialized resources.
   * Configure role-based access control (RBAC), network security, and cost management policies.
2. **Implement Generative AI Solutions and Azure OpenAI (30–35%)**
   * Deploy and configure Azure OpenAI models (GPT models, Embeddings, DALL-E).
   * Implement prompt engineering, fine-tuning, and Retrieval-Augmented Generation (RAG) patterns using Azure AI Search.
3. **Build and Deploy AI Agents & Agentic Workflows (25–30%)**
   * Build autonomous agents using Microsoft Foundry, Agent Service, and Model Context Protocol (MCP) tools.
   * Implement multi-agent coordination, function calling, and state management.
4. **Implement Specialized AI Solutions - NLP & Visual Data (15–20%)**
   * Integrate Computer Vision, Document Intelligence, and Content Safety features.
   * Monitor model performance and ensure responsible AI deployment.

🔗 **Useful Links & Resources:**
* [Microsoft Learn Official Credentials Hub](https://learn.microsoft.com/credentials/)
* [Azure AI Developer Learning Paths](https://learn.microsoft.com/training/azure/)
* [Microsoft Exam Registration & Scheduling](https://learn.microsoft.com/credentials/certifications/)

---

## ⚠️ Important Notes & Cost Breakdown
- **Fast-Evolving Ecosystem:** As these labs leverage cutting-edge AI technologies developed in late 2026, some UI elements in the Azure Portal, SDK methods, or service names may evolve over time. Always cross-reference with official Microsoft documentation when in doubt.

- **Cost Management:** All labs were executed using an Azure Free Trial account with initial credits. The total cost incurred across the entire repository was roughly €2 (with only one minor lab pending execution). Be sure to pause or delete deployed resources—especially Azure OpenAI deployments and agent services—to prevent unexpected credit usage or billing.

---

## 📋 Prerequisites & Setup

Before running the labs, make sure you have the following tools installed and configured:

* 🐍 [**Python (v3.11+)**](https://www.python.org/downloads/): Required for running the lab scripts and SDKs.
* ⚡ [**UV Package Manager**](https://docs.astral.sh/uv/getting-started/installation/): Used for fast, reliable dependency and environment management.
* 💻 [**Visual Studio Code**](https://code.visualstudio.com/): Recommended IDE with the [Python Extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python) and [Azure Tools Extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azurepack).
* ☁️ [**Azure Subscription**](https://azure.microsoft.com/en-us/free/): An active Azure subscription (Free Trial with initial credits works).
* 🔧 [**Azure CLI**](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli): Essential for authenticating and managing Azure resources from your terminal.

---

## 🚀 Quick Start Guide

Follow these steps to replicate the environment and run the module scripts locally:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/azure-ai-103.git

   cd azure-ai-103
   ```

2. **Set up the virtual environment with UV:**

    ```bash
    uv sync
    ```

3. **Authenticate with Azure:**

    ```bash
    az login
    ```

4. **Configure Environment Variables:**
    Copy the example environment file in the corresponding module folder (e.g., .env.example) to .env and fill in your Azure endpoints and API keys:

    ```bash
    cp .env.example .env
    ```

5. **Run a lab module:**
    Activate your environment or run directly via uv:

    ```bash
    uv run python modules/02-ai-agents/01-foundry-agent-dev-vscode/src/agent_with_functions.py
    ```

---

## 👨‍💻 Author & Connect

<p align="left">
  <a href="https://www.linkedin.com/in/paula-mart%C3%ADn-palomeque/"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
</p>
 

---

## 📄 License

This repository is distributed under the terms of the [LICENSE](LICENSE) file. If you find these lab notes and completed code helpful for your learning journey, a star ⭐ or attribution is greatly appreciated!