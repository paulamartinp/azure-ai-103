"""
Azure AI Foundry Agent with Model Context Protocol (MCP) Tools
--------------------------------------------------------------
This script connects to an Azure AI Project, initializes an MCP tool with
approval requirements, creates an agent, manages conversation threads, handles
interactive MCP approval requests automatically, and cleans up the agent version upon completion.
"""

import os
from dotenv import load_dotenv

# Add references
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition, MCPTool
from openai.types.responses.response_input_param import (
    McpApprovalResponse,
    ResponseInputParam,
)

print("[DEBUG] Starting Azure AI Foundry MCP Agent script...")

# Load environment variables from .env file
load_dotenv()
project_endpoint = os.getenv("PROJECT_ENDPOINT")
model_deployment = os.getenv("MODEL_DEPLOYMENT_NAME")

# Connect to the agents client
print("[DEBUG] Connecting to Azure AI Project and OpenAI clients...")
with (
    DefaultAzureCredential() as credential,
    AIProjectClient(endpoint=project_endpoint, credential=credential) as project_client,
    project_client.get_openai_client() as openai_client,
):
    print("[DEBUG] Successfully connected to project and OpenAI clients.")

    # Initialize agent MCP tool
    print("[DEBUG] Initializing MCPTool ('api-specs')...")
    mcp_tool = MCPTool(
        server_label="api-specs",
        server_url="https://learn.microsoft.com/api/mcp",
        require_approval="always",
    )

    # Create a new agent with the MCP tool
    print("[DEBUG] Creating agent version...")
    agent = project_client.agents.create_version(
        agent_name="MyAgent",
        definition=PromptAgentDefinition(
            model=model_deployment,
            instructions="You are a helpful agent that can use MCP tools to assist users. Use the available MCP tools to answer questions and perform tasks.",
            tools=[mcp_tool],
        ),
    )
    print(
        f"[DEBUG] Agent created successfully (id: {agent.id}, name: {agent.name}, version: {agent.version})"
    )

    # Create conversation thread
    print("[DEBUG] Creating conversation thread...")
    conversation = openai_client.conversations.create()
    print(f"[DEBUG] Conversation created (id: {conversation.id})")

    # Send initial request that will trigger the MCP tool
    initial_prompt = "Give me the Azure CLI commands to create an Azure Container App with a managed identity."
    print(f"[DEBUG] Sending initial request to agent: '{initial_prompt}'")
    response = openai_client.responses.create(
        conversation=conversation.id,
        input=initial_prompt,
        extra_body={"agent_reference": {"name": agent.name, "type": "agent_reference"}},
    )
    print(f"[DEBUG] Initial response received.")

    # Process any MCP approval requests that were generated
    # The agent may issue several tool calls, each needing its own approval,
    # so we loop until there are none left.
    approval_round = 1
    while True:
        # Collect any MCP approval requests from the latest response
        input_list: ResponseInputParam = []
        approval_count = 0
        for item in response.output:
            if item.type == "mcp_approval_request":
                approval_count += 1
                print(
                    f"[DEBUG] [Round {approval_round}] Found MCP approval request ID: {item.id} for server: {item.server_label}"
                )
                if item.server_label == "api-specs" and item.id:
                    # Automatically approve the MCP request to allow the agent to proceed
                    print(f"[DEBUG] Automatically approving MCP request {item.id}...")
                    input_list.append(
                        McpApprovalResponse(
                            type="mcp_approval_response",
                            approve=True,
                            approval_request_id=item.id,
                        )
                    )

        # No more approvals needed -> the agent has produced its final response
        if not input_list:
            print(
                f"[DEBUG] No more MCP approval requests found. Exiting approval loop."
            )
            break

        print(
            f"[DEBUG] Sending {len(input_list)} approval response(s) back to the agent..."
        )
        # Send the approval response back and retrieve the next response
        response = openai_client.responses.create(
            input=input_list,
            previous_response_id=response.id,
            extra_body={
                "agent_reference": {"name": agent.name, "type": "agent_reference"}
            },
        )
        approval_round += 1

    print(f"\nAgent response: {response.output_text}")

    # Clean up resources by deleting the agent version
    print(
        f"[DEBUG] Cleaning up: Deleting agent '{agent.name}' version {agent.version}..."
    )
    project_client.agents.delete_version(
        agent_name=agent.name, agent_version=agent.version
    )
    print("[DEBUG] Agent deleted successfully.")

print("[DEBUG] Script execution completed.")
