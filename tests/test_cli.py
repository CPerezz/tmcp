"""Tests for CLI module."""

import pytest
from typer.testing import CliRunner

from tmcp import VERSION
from tmcp.cli.main import app

runner = CliRunner()


def test_version_command():
    """Test version command output."""
    result = runner.invoke(app, ["version"])
    assert result.exit_code == 0
    assert VERSION in result.stdout


def test_status_command():
    """Test status command output."""
    result = runner.invoke(app, ["status"])
    assert result.exit_code == 0
    assert "TMCP Status" in result.stdout
    assert "Version" in result.stdout


def test_help_command():
    """Test help command output."""
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "Telegram MCP Server" in result.stdout
    assert "auth" in result.stdout
    assert "server" in result.stdout
    assert "status" in result.stdout