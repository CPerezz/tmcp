"""Main CLI application for tmcp."""

import asyncio
import json
from functools import wraps
from pathlib import Path
from typing import Optional

import typer
from dotenv import load_dotenv
from rich import print
from rich.console import Console
from rich.json import JSON
from rich.panel import Panel
from rich.table import Table

from tmcp import VERSION

# Load .env file if it exists
load_dotenv()

console = Console()
app = typer.Typer(
    name="tmcp",
    help="Telegram MCP Server - Connect AI assistants to Telegram",
    add_completion=True,
    rich_markup_mode="rich",
)


def typer_async(f):
    """Decorator to run async functions in typer commands."""

    @wraps(f)
    def wrapper(*args, **kwargs):
        return asyncio.run(f(*args, **kwargs))

    return wrapper


@app.command()
def version():
    """Show tmcp version."""
    print(f"[bold cyan]tmcp[/bold cyan] version [bold green]{VERSION}[/bold green]")


@app.command()
@typer_async
async def auth(
    phone: Optional[str] = typer.Option(
        None,
        "--phone",
        "-p",
        help="Phone number with country code (e.g., +1234567890)",
        envvar="TELEGRAM_PHONE",
    ),
    api_id: Optional[str] = typer.Option(
        None,
        "--api-id",
        help="Telegram API ID",
        envvar="TELEGRAM_API_ID",
    ),
    api_hash: Optional[str] = typer.Option(
        None,
        "--api-hash",
        help="Telegram API Hash",
        envvar="TELEGRAM_API_HASH",
    ),
    session_name: str = typer.Option(
        "default",
        "--session",
        "-s",
        help="Session name for multiple accounts",
    ),
):
    """Authenticate with Telegram."""
    from tmcp.client.telegram import connect_to_telegram

    console.print(
        Panel(
            "[bold yellow]Telegram Authentication[/bold yellow]\n\n"
            "This command will guide you through authenticating with Telegram.\n"
            "You'll need your API credentials from https://my.telegram.org",
            title="[bold]Authentication[/bold]",
            border_style="cyan",
        )
    )

    # Check for required credentials
    if not api_id:
        api_id = typer.prompt("Enter your Telegram API ID")
    if not api_hash:
        api_hash = typer.prompt("Enter your Telegram API Hash", hide_input=True)
    if not phone:
        phone = typer.prompt("Enter your phone number (with country code)")

    console.print(f"\n[cyan]Authenticating as:[/cyan] {phone}")
    console.print(f"[cyan]Session name:[/cyan] {session_name}")

    try:
        await connect_to_telegram(api_id, api_hash, phone, session_name)
        console.print("[bold green]✓ Authentication successful![/bold green]")
    except Exception as e:
        console.print(f"[bold red]✗ Authentication failed: {e}[/bold red]")
        raise typer.Exit(code=1)


@app.command()
@typer_async
async def server(
    stdio: bool = typer.Option(
        False,
        "--stdio",
        help="Run in stdio mode for Claude Desktop integration",
    ),
    host: str = typer.Option(
        "localhost",
        "--host",
        help="Host to bind the server to",
        envvar="MCP_SERVER_HOST",
    ),
    port: int = typer.Option(
        3000,
        "--port",
        help="Port to bind the server to",
        envvar="MCP_SERVER_PORT",
    ),
    debug: bool = typer.Option(
        False,
        "--debug",
        help="Enable debug logging",
    ),
):
    """Start the MCP server."""
    import logging
    from tmcp.server.mcp import run_mcp_server_stdio, run_mcp_server_http

    if debug:
        logging.basicConfig(level=logging.DEBUG)
    else:
        logging.basicConfig(level=logging.INFO)

    if stdio:
        console.print("[bold green]Starting MCP server in stdio mode...[/bold green]")
        console.print("[dim]Ready for Claude Desktop integration[/dim]")
        await run_mcp_server_stdio()
    else:
        console.print(
            f"[bold green]Starting MCP server on {host}:{port}...[/bold green]"
        )
        try:
            await run_mcp_server_http(host, port)
        except NotImplementedError:
            console.print(
                "[yellow]HTTP server mode not yet implemented. Use --stdio for now.[/yellow]"
            )
            raise typer.Exit(code=1)


@app.command()
def status():
    """Show current status and session information."""
    table = Table(title="TMCP Status", show_header=True, header_style="bold cyan")
    table.add_column("Property", style="cyan", no_wrap=True)
    table.add_column("Value", style="green")

    table.add_row("Version", VERSION)
    table.add_row("Sessions Directory", "~/.tmcp/sessions")
    table.add_row("Active Sessions", "0")  # TODO: Check actual sessions
    table.add_row("Server Status", "Not Running")  # TODO: Check actual status

    console.print(table)


@app.command()
def config(
    list_all: bool = typer.Option(
        False,
        "--list",
        "-l",
        help="List all configuration values",
    ),
    set_value: Optional[str] = typer.Option(
        None,
        "--set",
        help="Set a configuration value (format: key=value)",
    ),
    get_value: Optional[str] = typer.Option(
        None,
        "--get",
        help="Get a specific configuration value",
    ),
):
    """Manage tmcp configuration."""
    if list_all:
        console.print("[bold cyan]Current Configuration:[/bold cyan]")
        # TODO: Load and display actual config
        console.print("  [dim]No configuration set[/dim]")
    elif set_value:
        key, value = set_value.split("=", 1)
        console.print(f"Setting [cyan]{key}[/cyan] = [green]{value}[/green]")
        # TODO: Actually save config
    elif get_value:
        console.print(f"Getting [cyan]{get_value}[/cyan]")
        # TODO: Actually get config value
    else:
        console.print("[yellow]Use --list, --get, or --set options[/yellow]")


@app.command()
def setup():
    """Interactive setup wizard for first-time users."""
    console.print(
        Panel(
            "[bold green]Welcome to TMCP Setup Wizard![/bold green]\n\n"
            "This wizard will help you:\n"
            "• Get Telegram API credentials\n"
            "• Configure authentication\n"
            "• Set up Claude Desktop integration\n"
            "• Test your connection",
            title="[bold]Setup Wizard[/bold]",
            border_style="green",
        )
    )

    # TODO: Implement interactive setup
    console.print("\n[yellow]Setup wizard not yet implemented.[/yellow]")


@app.command()
@typer_async
async def list_tools():
    """List available MCP tools."""
    from tmcp.server import mcp

    table = Table(title="Available MCP Tools")
    table.add_column("Name", style="cyan")
    table.add_column("Description", style="magenta")
    table.add_column("Schema", style="green")

    for tool in await mcp.list_tools():
        json_data = json.dumps(tool.inputSchema.get("properties", {}))
        table.add_row(tool.name, tool.description or "", JSON(json_data))

    console.print(table)


@app.command()
@typer_async
async def call_tool(
    name: str = typer.Argument(help="Name of the tool to call"),
    arguments: str = typer.Option(
        "{}",
        "--args",
        "-a",
        help="Arguments for the tool as JSON string",
    ),
):
    """Call an MCP tool directly."""
    from tmcp.server import mcp

    try:
        args = json.loads(arguments)
        console.print(f"[cyan]Calling tool:[/cyan] {name}")
        console.print(f"[cyan]Arguments:[/cyan] {args}")

        results = await mcp.call_tool(name, args)
        for result in results:
            if hasattr(result, "text"):
                console.print(result.text)
            else:
                console.print(result)
    except json.JSONDecodeError:
        console.print("[red]Error: Invalid JSON arguments[/red]")
        raise typer.Exit(code=1)
    except Exception as e:
        console.print(f"[red]Error calling tool: {e}[/red]")
        raise typer.Exit(code=1)


@app.command()
@typer_async
async def logout(
    session_name: str = typer.Option(
        "default",
        "--session",
        "-s",
        help="Session name to logout",
    ),
):
    """Logout from Telegram and clear session."""
    from tmcp.client.telegram import logout_from_telegram

    try:
        await logout_from_telegram(session_name)
        console.print("[bold green]✓ Logged out successfully![/bold green]")
    except Exception as e:
        console.print(f"[bold red]✗ Logout failed: {e}[/bold red]")
        raise typer.Exit(code=1)


def main():
    """Main entry point."""
    app()


if __name__ == "__main__":
    main()