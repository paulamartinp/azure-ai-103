# Module 02: Custom Tools Integration

This module demonstrates how to extend the capabilities of an AI agent by integrating custom tools (`functions.py`) for the agent to invoke at runtime.

## Project Structure
- `src/`: Contains the agent source code (`agent.py`), custom tools (`functions.py`), and supporting data[cite: 1].
- `azure_instructions.pdf` & `screenshots.ipynb`: Guides and visual walkthroughs for configuring Azure resources[cite: 1].
- `.env` / `.env.example`: Environment variables configuration[cite: 1].

---

## Model Setup (VS Code / Azure Portal)

Before running the agent, make sure you have deployed a model using the **Foundry Toolkit for VS Code** extension (refer to `azure_instructions.pdf` or `screenshots.ipynb` for step-by-step visuals)[cite: 1]:

1. Open the **Azure Resources** view in VS Code.
2. Connect to your Azure subscription and create/select your **Microsoft Foundry** resource group.
3. Under the **Models** section, select and deploy the required model.
4. Copy the `.env.example` file to create a new `.env` file in the `src/` directory, and populate it with the corresponding endpoint and deployment details:
   ```bash
   cp .env.example .env
   ```

---

## How to Run the Application

1. Open an integrated terminal in the `src/` directory.
2. Log in to your Azure account:
   ```bash
   az login
   ```

3. Run the Python agent:
    ```bash
    uv run <path><to> agent.py
    ```
4. When prompted, test with a prompt such as:

    ```text
    Find me the next event I can see from South America and give me the cost for 5 hours of premium telescope time at normal priority.
    ```

    ```text
    Generate that information in a report for Bellows College.
    ```
    (This will automatically create a new file named report-<event-type>.txt in the workspace).

5. Type quit to exit the application, or deactivate to exit the Python virtual environment.

    Tip: If the application fails due to exceeding rate limits, wait a few seconds and try again.

## Resource Cleanup
To avoid incurring unnecessary Azure costs once you finish exploring:

1. Delete the Model: In VS Code, refresh the Azure Resources view, expand Models, right-click your deployed model, and select Delete.

2. Delete the Resource Group: Open the Azure portal, navigate to the resource group containing your Foundry resources, and click Delete resource group.