"""
Azure AI Foundry / Sequential Agent Orchestration & Workflow
-----------------------------------------------------------

This script demonstrates how to build a multi-agent sequential workflow using the
Microsoft Agent Framework (`agent_framework`) integrated with Azure AI Foundry chat
clients and `SequentialBuilder` orchestration.

LAB PROGRESSION & KEY CONCEPTS DEMONSTRATED:
-------------------------------------------
1. Asynchronous Execution & Client Initialization:
    - Uses `asyncio` for non-blocking agent invocation and pipeline execution.
    - Connects to Azure AI Foundry via `FoundryChatClient` and `AzureCliCredential`.

2. Sequential Agent Orchestration (`SequentialBuilder`):
    - Chains multiple specialized agents (`summarizer`, `classifier`, `action`)
      to execute tasks in a strict, linear progression.
    - Uses `output_from="all"` to capture intermediate and final outputs across the pipeline.

3. Structured Multi-Agent Processing & Tracing:
    - Iterates through pipeline messages dynamically, applying clear formatting and
      author attribution debug logs for tracking workflow state.
"""

import asyncio
import os
from typing import cast
from dotenv import load_dotenv

# Add references for agent framework and Azure authentication
from agent_framework import Message
from agent_framework.foundry import FoundryChatClient
from agent_framework.orchestrations import SequentialBuilder
from azure.identity import AzureCliCredential

# Load local environment configuration from .env file
load_dotenv()


async def main():
    """Main entry point for initializing the multi-agent sequential pipeline,
    processing customer feedback asynchronously, and printing structured results.
    """
    # Clear the console for a clean terminal output view
    os.system("cls" if os.name == "nt" else "clear")

    print("=" * 70)
    print("Initializing Azure AI Foundry Sequential Workflow Demo...")
    print("=" * 70)

    # -------------------------------------------------------------------------
    # 1. Define Specialized Agent Instructions
    # -------------------------------------------------------------------------
    summarizer_instructions = """
    Summarize the customer's feedback in one short sentence. Keep it neutral and concise.
    Example output:
    App crashes during photo upload.
    User praises dark mode feature.
    """

    classifier_instructions = """
    Classify the feedback as one of the following: Positive, Negative, or Feature request.
    """

    action_instructions = """
    Based on the summary and classification, suggest the next action in one short sentence.
    Example output:
    Escalate as a high-priority bug for the mobile team.
    Log as positive feedback to share with design and marketing.
    Log as enhancement request for product backlog.
    """

    # -------------------------------------------------------------------------
    # 2. Establish Connection & Initialize Foundry Chat Client
    # -------------------------------------------------------------------------
    print("\n[Connecting to Azure AI Foundry Project...]")
    credential = AzureCliCredential()

    chat_client = FoundryChatClient(
        credential=credential,
        project_endpoint=os.getenv("AZURE_AI_PROJECT_ENDPOINT"),
        model=os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME"),
    )
    print(
        f"-> Successfully initialized client for deployment: {os.getenv('AZURE_AI_MODEL_DEPLOYMENT_NAME')}"
    )

    # -------------------------------------------------------------------------
    # 3. Instantiate Specialized Agents
    # -------------------------------------------------------------------------
    print("\n[Instantiating specialized agents...]")

    summarizer_agent = chat_client.as_agent(
        name="SummarizerAgent",
        instructions=summarizer_instructions,
    )
    print("   - Created agent: SummarizerAgent")

    classifier_agent = chat_client.as_agent(
        name="ClassifierAgent",
        instructions=classifier_instructions,
    )
    print("   - Created agent: ClassifierAgent")

    action_agent = chat_client.as_agent(
        name="ActionAgent",
        instructions=action_instructions,
    )
    print("   - Created agent: ActionAgent")

    # -------------------------------------------------------------------------
    # 4. Prepare Customer Feedback Payload
    # -------------------------------------------------------------------------
    feedback = """
    I use the dashboard every day to monitor metrics, and it works well overall. 
    But when I'm working late at night, the bright screen is really harsh on my eyes. 
    If you added a dark mode option, it would make the experience much more comfortable.
    """

    print("\n--- [DEBUG: INPUT FEEDBACK PAYLOAD] ---")
    print(feedback.strip())
    print("----------------------------------------\n")

    # -------------------------------------------------------------------------
    # 5. Build and Run Sequential Orchestration Workflow
    # -------------------------------------------------------------------------
    print("[Building sequential workflow orchestration pipeline...]")

    # The agents will process the feedback sequentially in the order added.
    # The output_from="all" parameter ensures outputs from all participating agents are collected.
    workflow = SequentialBuilder(
        participants=[summarizer_agent, classifier_agent, action_agent],
        output_from="all",
    ).build()

    print("[Executing workflow pipeline asynchronously...]\n")

    try:
        # Run the workflow with the initial customer feedback prompt
        result = await workflow.run(f"Customer feedback: {feedback}")
        outputs = result.get_outputs()

        # ---------------------------------------------------------------------
        # 6. Display Structured Pipeline Outputs
        # ---------------------------------------------------------------------
        print("=" * 70)
        print("# Sequential Workflow Execution Results:")
        print("=" * 70)

        step_counter = 1
        for response in outputs:
            for msg in cast(list[Message], response.messages):
                author_name = msg.author_name or (
                    "Assistant" if msg.role == "assistant" else "User"
                )
                print(f"\n{'-' * 60}")
                print(
                    f"Step {step_counter:02d} | Agent: [{author_name}] (Role: {msg.role})"
                )
                print(f"{'-' * 60}")
                print(msg.text.strip())
                step_counter += 1

        print(f"\n{'-' * 60}")
        print("[Pipeline execution completed successfully.]\n")

    except Exception as e:
        # Catch and debug runtime execution failures
        print(f"\n[Error during workflow execution]: {e}")


if __name__ == "__main__":
    # Execute the asynchronous main routine
    asyncio.run(main())
