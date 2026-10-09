# Module 01: Building an IT Support Agent with Microsoft Foundry

This guide demonstrates how to create, configure, and interact with an IT Support Agent using Microsoft Foundry and Visual Studio Code. The project uses File Search and Code Interpreter tools to answer policy questions and analyze system performance metrics.

---

## Features

- **Grounding Data Search (`File Search`)**: Grounded in company documentation (`IT_Policy.txt`) to answer technical and policy inquiries.
- **Data Analysis (`Code Interpreter`)**: Programmatically processes performance metrics (`system_performance.csv`) to compute statistics and build data visualizations.

---

## Project Structure

```text
.
├── src/
│   ├── .env.example              # Environment template configuration
│   ├── IT_Policy.txt             # Policy documentation for grounding
│   ├── system_performance.csv    # Metrics dataset for analysis
│   └── agent_with_functions.py   # Main Python client application
└── README.md
```

## Prerequisites & Setup
+ In a web browser, open the Foundry portal at https://ai.azure.com and sign in.


+ Select Create a new project


+ Once created, go to Build > Agents > New agent

+ Set the Agent name to `it-support-agent`

## Configure Agent Instructions and Tools
+ In the agent playground, set the Instructions to:
    ```text
    You are an IT Support Agent for Contoso Corporation.
    You help employees with technical issues and IT policy questions.

    Guidelines:
    - Always be professional and helpful
    - Use the IT policy documentation to answer questions accurately
    - If you don't know the answer, admit it and suggest contacting IT support directly
    - When creating tickets, collect all necessary information before proceeding
    ```

+ In the Tools section of the playground, click Add, and select both File search and Code interpreter.

+ Next to Add, click Upload files. Upload `src/IT_Policy.txt` and attach it to index.

+ Next to Code interpreter, select + Files and upload `src/system_performance.csv`.

+ Click Save to finalize your agent configuration.

## Set Up Local Environment & Run Code
+ Execute the following command in your terminal to create your .env configuration file from the template:

    ```bash
    cp src/.env.example src/.env
    ```
    Open src/.env and insert your Foundry project endpoint:

    ```bash
    PROJECT_ENDPOINT=<your_project_endpoint>
    AGENT_NAME=it-support-agent
    ```

+  Authenticate with Azure
    Log into your Azure CLI session:

    ```bash
    az login
    ```

+ Run the Application
    Ensure uv is installed, then activate your environment and execute the client application:

    ```bash
    source .venv/bin/activate
    ```
    ```bash
    uv run <path><to>agent_with_functions.py
    ```

+  Suggested Test Prompts
    Once the agent starts in your terminal, try the following prompts:


    ```text
    What's the policy for password resets?
    ```
    ```text
    Analyze the system performance data and identify any periods where CPU usage exceeded 80%
    ```
    ```text
    Create a line chart showing memory usage trends over time
    ```
    ```text
    What are the average, minimum, and maximum values for disk usage in the performance data?
    ```