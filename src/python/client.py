import os
from mcp import ClientSession, StdioServerParameters, types
from mcp.client.stdio import stdio_client
from pydantic import AnyUrl
import asyncio

from llm import call_llm

# Create server parameters for stdio connection
server_params = StdioServerParameters(
    command="python",
    args=[os.path.join(os.path.dirname(__file__), "server.py")],
    env={},
)


async def read_resource(uri: str):
    """Read a resource by its full URI (e.g. 'room://Study')."""
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            resource_content = await session.read_resource(AnyUrl(uri))
            return resource_content.contents[0].text


async def run_tool(tool: str, args: dict, prompt: str, system_prompt: str = ""):
    """Call an MCP tool and pass the result through an LLM."""
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            result = await session.call_tool(tool, arguments=args)
            context = result.content[0].text if result.content else ""
            r = call_llm(
                prompt,
                f"This is what's known about you: {context} and this is your personality {system_prompt}",
            )
            return f"{r}"


async def get_prompt(prompt_name: str, args: dict):
    """Retrieve a prompt template from the server."""
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            result = await session.get_prompt(prompt_name, arguments=args)
            return result


async def main():
    # Example: read a resource
    result = await read_resource("item://Binoculars")
    print("Item resource:", result)

    # Example: list rooms
    rooms = await read_resource("room://list")
    print("Rooms:", rooms)


if __name__ == "__main__":
    asyncio.run(main())
