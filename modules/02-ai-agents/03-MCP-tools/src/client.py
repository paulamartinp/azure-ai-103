"""
Azure AI Foundry Inventory MCP Client Agent
-------------------------------------------
This script establishes a local standard-IO (stdio) connection to an MCP server,
dynamically discovers its available inventory and sales tools, exposes them as Azure
AI Foundry FunctionTools to an agent, and manages an interactive asynchronous
chat session that resolves tool calls and cleans up resources on exit.
"""

import os
import asyncio
import json
from dotenv import load_dotenv
from contextlib import AsyncExitStack
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import FunctionTool, PromptAgentDefinition
from azure.identity import DefaultAzureCredential
from openai.types.responses.response_input_param import (
    FunctionCallOutput,
    ResponseInputParam,
)

# Add references
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# Clear the console
os.system("cls" if os.name == "nt" else "clear")

# Load environment variables from .env file
load_dotenv()
project_endpoint = os.getenv("PROJECT_ENDPOINT")
model_deployment = os.getenv("MODEL_DEPLOYMENT_NAME")


async def connect_to_server(exit_stack: AsyncExitStack) -> ClientSession:
    """
    Spawns and connects to the local MCP server via stdio transport,
    initializes the client session, and lists available tools.

    Args:
        exit_stack (AsyncExitStack): Context manager to handle async resource lifecycles.

    Returns:
        ClientSession: The active MCP client session connected to the server.
    """
    print("[DEBUG] Preparing server parameters for 'server.py'...")
    server_params = StdioServerParameters(
        command="python", args=["server.py"], env=None
    )

    # Start the MCP server
    print("[DEBUG] Starting MCP server process via stdio transport...")
    stdio_transport = await exit_stack.enter_async_context(stdio_client(server_params))
    stdio, write = stdio_transport

    # Create an MCP client session
    print("[DEBUG] Initializing MCP ClientSession...")
    session = await exit_stack.enter_async_context(ClientSession(stdio, write))
    await session.initialize()
    print("[DEBUG] MCP ClientSession initialized successfully.")

    # List available tools
    response = await session.list_tools()
    tools = response.tools
    print(
        f"\n[DEBUG] Connected to server with tools discovered: {[tool.name for tool in tools]}"
    )

    return session


async def chat_loop(session: ClientSession) -> None:
    """
    Manages the connection to Azure AI Foundry, builds dynamic function tools
    from discovered MCP tools, creates the inventory agent, and runs the interactive chat loop.

    Args:
        session (ClientSession): The active MCP client session.
    """
    print("[DEBUG] Connecting to Azure AI Project and OpenAI clients...")
    with (
        DefaultAzureCredential() as credential,
        AIProjectClient(
            endpoint=project_endpoint, credential=credential
        ) as project_client,
        project_client.get_openai_client() as openai_client,
    ):
        print("[DEBUG] Successfully connected to Azure project and OpenAI clients.")

        # Get the mcp tools available from the server
        print("[DEBUG] Fetching available MCP tools from session...")
        response = await session.list_tools()
        tools = response.tools

        # Build a function for each tool
        def make_tool_func(tool_name: str):
            async def tool_func(**kwargs):
                print(
                    f"[DEBUG] Executing MCP server tool call -> name: '{tool_name}', args: {kwargs}"
                )
                result = await session.call_tool(tool_name, kwargs)
                print(f"[DEBUG] MCP tool '{tool_name}' executed successfully.")
                return result

            tool_func.__name__ = tool_name
            return tool_func

        # Store the functions in a dictionary for easy access when processing function calls
        functions_dict = {tool.name: make_tool_func(tool.name) for tool in tools}
        print(
            f"[DEBUG] Created local functions dictionary for tools: {list(functions_dict.keys())}"
        )

        # Create FunctionTool definitions for the agent
        print("[DEBUG] Building Azure AI FunctionTool definitions...")
        mcp_function_tools = []
        for tool in tools:
            function_tool = FunctionTool(
                name=tool.name,
                description=tool.description,
                parameters={
                    "type": "object",
                    "properties": {},
                    "additionalProperties": False,
                },
                strict=True,
            )
            mcp_function_tools.append(function_tool)
        print(
            f"[DEBUG] Configured {len(mcp_function_tools)} FunctionTool definition(s)."
        )

        # Create the agent
        print("[DEBUG] Creating inventory agent version in Azure AI Foundry...")
        agent = project_client.agents.create_version(
            agent_name="inventory-agent",
            definition=PromptAgentDefinition(
                model=model_deployment,
                instructions="""
                You are an inventory assistant. Here are some general guidelines:
                - Recommend restock if item inventory < 10  and weekly sales > 15
                - Recommend clearance if item inventory > 20 and weekly sales < 5
                """,
                tools=mcp_function_tools,
            ),
        )
        print(
            f"[DEBUG] Agent created successfully (id: {agent.id}, name: {agent.name}, version: {agent.version})"
        )

        # Create a thread for the chat session
        conversation = openai_client.conversations.create()
        print(f"[DEBUG] Chat conversation thread created (id: {conversation.id})")

        # Create an input list to hold function call outputs to send back to the model
        input_list: ResponseInputParam = []

        while True:
            user_input = input(
                "\nEnter a prompt for the inventory agent. Use 'quit' to exit.\nUSER: "
            ).strip()
            if user_input.lower() == "quit":
                print("[DEBUG] User requested exit.")
                print("Exiting chat.")
                break

            print(f"[DEBUG] Processing user prompt: '{user_input}'")

            # Send a prompt to the agent
            openai_client.conversations.items.create(
                conversation_id=conversation.id,
                items=[{"type": "message", "role": "user", "content": user_input}],
            )
            print("[DEBUG] User prompt added to conversation history.")

            # Retrieve the agent's response, which may include function calls to the MCP server tools
            print("[DEBUG] Requesting response from agent...")
            response = openai_client.responses.create(
                conversation=conversation.id,
                extra_body={
                    "agent_reference": {"name": agent.name, "type": "agent_reference"}
                },
                input=input_list,
            )
            print(f"[DEBUG] Response status received: {response.status}")

            # Check the run status for failures
            if response.status == "failed":
                print(f"Response failed: {response.error}")

            # Process function calls
            for item in response.output:
                if item.type == "function_call":
                    function_name = item.name
                    kwargs = json.loads(item.arguments)
                    print(
                        f"[DEBUG] Agent triggered function call: '{function_name}' with args: {kwargs}"
                    )

                    required_function = functions_dict.get(function_name)

                    # Invoke the function
                    output = await required_function(**kwargs)

                    # Append the output text
                    input_list.append(
                        FunctionCallOutput(
                            type="function_call_output",
                            call_id=item.call_id,
                            output=output.content[0].text,
                        )
                    )
                    print(
                        f"[DEBUG] Appended tool execution output for call ID: {item.call_id}"
                    )

            # Send function call outputs back to the model and retrieve a response
            if input_list:
                print(
                    "[DEBUG] Sending tool execution outputs back to the agent model..."
                )
                response = openai_client.responses.create(
                    input=input_list,
                    previous_response_id=response.id,
                    extra_body={
                        "agent_reference": {
                            "name": agent.name,
                            "type": "agent_reference",
                        }
                    },
                )
                print(
                    "[DEBUG] Received updated response from agent after tool resolution."
                )

            print(f"Agent response: {response.output_text}")

        # Delete the agent when done
        print("[DEBUG] Cleaning up: Deleting inventory agent version...")
        project_client.agents.delete_version(
            agent_name=agent.name, agent_version=agent.version
        )
        print("Deleted inventory agent.")


async def main() -> None:
    """
    Main asynchronous entry point. Sets up the exit stack for stdio transport cleanup
    and initiates the connection and chat loop.
    """
    print("[DEBUG] Starting main application routine...")
    exit_stack = AsyncExitStack()
    try:
        session = await connect_to_server(exit_stack)
        await chat_loop(session)
    finally:
        print("[DEBUG] Closing async exit stack resources...")
        await exit_stack.aclose()
        print("[DEBUG] Exit stack closed successfully.")


if __name__ == "__main__":
    asyncio.run(main())
