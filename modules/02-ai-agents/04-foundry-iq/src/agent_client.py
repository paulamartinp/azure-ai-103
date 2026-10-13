"""
Azure AI Foundry Agent with Foundry IQ & MCP Tool Approvals
-----------------------------------------------------------
This script connects to an Azure AI Foundry project, retrieves an existing
product expert agent, manages interactive conversation loops using the Azure AI
Conversations API, handles Model Context Protocol (MCP) approval requests for
secure knowledge base lookups, and tracks conversation history.
"""

import os
import json
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Load environment variables from .env file
load_dotenv()
project_endpoint = os.getenv("PROJECT_ENDPOINT")
agent_name = os.getenv("AGENT_NAME")

# Validate configuration settings
if not project_endpoint or not agent_name:
    raise ValueError("PROJECT_ENDPOINT and AGENT_NAME must be set in .env file")

print(f"[DEBUG] Environment validation passed.")

# Connect to the Azure AI project using explicit credential exclusions for local development
credential = DefaultAzureCredential(
    exclude_environment_credential=True, exclude_managed_identity_credential=True
)
project_client = AIProjectClient(credential=credential, endpoint=project_endpoint)

# Initialize the OpenAI-compatible client interface
openai_client = project_client.get_openai_client()

# Retrieve the target agent entity by name
agent = project_client.agents.get(agent_name=agent_name)
print(f"[DEBUG] Successfully retrieved agent entity.")
print(f"Connected to agent: {agent.name} (id: {agent.id})\n")

# Initialize a new server-side conversation context
conversation = openai_client.conversations.create(items=[])
print(f"[DEBUG] Created new conversation session.")
print(f"Created conversation (id: {conversation.id})\n")

# Client-side tracking array for conversation history
conversation_history = []


def send_message_to_agent(user_message):
    """
    Sends a user message to the AI agent, manages conversation items via the Azure AI
    Conversations API, handles Model Context Protocol (MCP) tool approval loops, and
    processes the final agent response including source citations.

    Parameters:
        user_message (str): The text query inputted by the user.

    Returns:
        str or None: The final text response from the agent, or None if an error occurred.
    """
    try:
        print("\nAgent: ", end="", flush=True)
        print(
            f"\n[DEBUG] Preparing to send user message to conversation ID: {conversation.id}"
        )

        # Add user message item to the server-side conversation
        openai_client.conversations.items.create(
            conversation_id=conversation.id,
            items=[{"type": "message", "role": "user", "content": user_message}],
        )

        # Mirror the user turn in local client-side history tracking
        conversation_history.append({"role": "user", "content": user_message})

        # Request initial agent generation
        print(f"[DEBUG] Invoking responses.create() for agent: {agent.name}")
        response = openai_client.responses.create(
            conversation=conversation.id,
            extra_body={
                "agent_reference": {"name": agent.name, "type": "agent_reference"}
            },
            input="",
        )

        # Loop continuously until the agent returns a response with zero pending tool approvals
        while True:
            output_items = getattr(response, "output", None) or []
            print(
                f"[DEBUG] Inspecting response output items count: {len(output_items)}"
            )

            approval_requests = [
                item
                for item in output_items
                if getattr(item, "type", None) == "mcp_approval_request"
            ]

            print(
                f"[DEBUG] Pending MCP approval requests found: {len(approval_requests)}"
            )
            if not approval_requests:
                print(
                    "[DEBUG] No approval required. Proceeding to response generation."
                )
                break

            approval_items = []
            for approval_request in approval_requests:
                print(f"\n[Approval required for: {approval_request.name}]\n")
                print(f"Server: {approval_request.server_label}")

                # Safely parse and display tool arguments for transparency
                try:
                    args = json.loads(approval_request.arguments)
                    print(f"Arguments: {json.dumps(args, indent=2)}\n")
                except Exception as json_err:
                    print(f"[DEBUG] Failed to parse tool arguments as JSON: {json_err}")
                    print(f"Arguments: {approval_request.arguments}\n")

                approval_input = (
                    input("Approve this action? (yes/no): ").strip().lower()
                )
                approved = approval_input in ["yes", "y"]
                print("Approving action...\n" if approved else "Action denied.\n")
                print(
                    f"[DEBUG] User choice recorded: approved={approved} for request ID: {approval_request.id}"
                )

                approval_items.append(
                    {
                        "type": "mcp_approval_response",
                        "approval_request_id": approval_request.id,
                        "approve": approved,
                    }
                )

            # Submit approval decisions back to the conversation workflow
            print(
                f"[DEBUG] Submitting {len(approval_items)} approval decision items to conversation."
            )
            openai_client.conversations.items.create(
                conversation_id=conversation.id, items=approval_items
            )

            # Trigger a new response iteration following the user's approval input
            print("[DEBUG] Generating next response turn post-approval...")
            response = openai_client.responses.create(
                conversation=conversation.id,
                extra_body={
                    "agent_reference": {"name": agent.name, "type": "agent_reference"}
                },
                input="",
            )

        # Extract and output the finalized text response
        if response and getattr(response, "output_text", None):
            response_text = response.output_text
            print(
                f"[DEBUG] Final response text extracted successfully (Length: {len(response_text)} chars)."
            )
            print(f"{response_text}\n")

            # Check for grounding citations or knowledge base source references
            if hasattr(response, "citations") and response.citations:
                print(f"[DEBUG] Found {len(response.citations)} citation reference(s).")
                print("\nSources:")
                for citation in response.citations:
                    source_label = (
                        citation.content
                        if hasattr(citation, "content")
                        else "Knowledge Base"
                    )
                    print(f"  - {source_label}")

            # Record assistant turn in local client history
            conversation_history.append({"role": "assistant", "content": response_text})

            return response_text
        else:
            print(
                "[DEBUG] Warning: Response object returned empty or missing output text."
            )
            print("No response received.\n")
            return None

    except Exception as e:
        print(
            f"\n[DEBUG] Exception encountered during message transmission: {type(e).__name__}"
        )
        print(f"\nError: {str(e)}\n")
        return None


def display_conversation_history():
    """
    Iterates through and pretty-prints the local client-side conversation history array.
    """
    print("\n" + "=" * 60)
    print("CONVERSATION HISTORY")
    print("=" * 60 + "\n")

    if not conversation_history:
        print("No conversation history recorded yet.\n")
    else:
        for turn in conversation_history:
            role = turn["role"].upper()
            content = turn["content"]
            print(f"{role}: {content}\n")

    print("=" * 60 + "\n")


def main():
    """
    Main interactive loop managing command line inputs, command routing ('history', 'quit'),
    and graceful exception handling.
    """
    print("Contoso Product Expert Agent")
    print("Ask questions about our outdoor and camping products.")
    print("Type 'history' to see conversation history, or 'quit' to exit.\n")

    while True:
        try:
            user_input = input("You: ").strip()

            if not user_input:
                continue

            if user_input.lower() == "quit":
                print("\nEnding conversation...")
                break

            if user_input.lower() == "history":
                display_conversation_history()
                continue

            # Route message to the agent client function
            send_message_to_agent(user_input)

        except KeyboardInterrupt:
            print("\n\nInterrupted by user via keyboard shortcut.")
            break
        except Exception as e:
            print(f"\n[DEBUG] Unexpected exception in main loop: {type(e).__name__}")
            print(f"\nUnexpected error: {str(e)}\n")

    print("\nConversation ended.")


if __name__ == "__main__":
    main()
