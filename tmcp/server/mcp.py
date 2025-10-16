"""MCP server implementation for tmcp."""

from __future__ import annotations

import asyncio
import inspect
import logging
import typing as t
from collections.abc import Sequence
from functools import cache

from mcp.server import Server
from mcp.types import (
    EmbeddedResource,
    ImageContent,
    Prompt,
    Resource,
    ResourceTemplate,
    TextContent,
    Tool,
)

import tmcp.tools as tools

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
app = Server("tmcp")


@cache
def enumerate_available_tools() -> t.Generator[tuple[str, Tool], t.Any, None]:
    """Enumerate all available MCP tools."""
    for _, tool_args in inspect.getmembers(tools, inspect.isclass):
        if issubclass(tool_args, tools.ToolArgs) and tool_args != tools.ToolArgs:
            logger.debug("Found tool: %s", tool_args)
            description = tools.tool_description(tool_args)
            yield description.name, description


mapping: dict[str, Tool] = dict(enumerate_available_tools())


@app.list_prompts()
async def list_prompts() -> list[Prompt]:
    """List available prompts."""
    return []


@app.list_resources()
async def list_resources() -> list[Resource]:
    """List available resources."""
    return []


@app.list_tools()
async def list_tools() -> list[Tool]:
    """List available tools."""
    return list(mapping.values())


@app.list_resource_templates()
async def list_resource_templates() -> list[ResourceTemplate]:
    """List available resource templates."""
    return []


@app.progress_notification()
async def progress_notification(
    progress: str | int, p: float, s: float | None
) -> None:
    """Handle progress notifications."""
    logger.debug(f"Progress: {progress} - {p}%")


@app.call_tool()
async def call_tool(
    name: str, arguments: t.Any
) -> Sequence[TextContent | ImageContent | EmbeddedResource]:
    """Handle tool calls from MCP clients."""
    if not isinstance(arguments, dict):
        raise TypeError("arguments must be dictionary")

    tool = mapping.get(name)
    if not tool:
        raise ValueError(f"Unknown tool: {name}")

    try:
        args = tools.tool_args(tool, **arguments)
        return await tools.tool_runner(args)
    except Exception as e:
        logger.exception("Error running tool: %s", name)
        raise RuntimeError(f"Caught Exception. Error: {e}") from e


async def run_mcp_server_stdio() -> None:
    """Run MCP server in stdio mode."""
    from mcp.server.stdio import stdio_server

    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())


async def run_mcp_server_http(host: str = "localhost", port: int = 3000) -> None:
    """Run MCP server in HTTP mode."""
    # TODO: Implement HTTP server mode
    raise NotImplementedError("HTTP server mode not yet implemented")


def main() -> None:
    """Main entry point for the MCP server."""
    asyncio.run(run_mcp_server_stdio())


if __name__ == "__main__":
    main()