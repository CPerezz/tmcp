# TMCP - Telegram MCP Server 🤖💬

A powerful Model Context Protocol (MCP) server that enables AI assistants to interact with Telegram through the MTProto protocol.

## 🙏 Attribution

**This project is inspired by and builds upon concepts from [mcp-telegram](https://github.com/sparfenyuk/mcp-telegram) by [@sparfenyuk](https://github.com/sparfenyuk).**

We gratefully acknowledge their pioneering work in connecting Telegram with MCP. While TMCP is built from scratch with its own architecture, the original mcp-telegram project provided invaluable inspiration for bringing Telegram capabilities to AI assistants.

## 🌟 Features

- **Full Telegram Integration**: Access chats, messages, and media through MTProto
- **MCP Protocol Support**: Seamlessly integrate with Claude, GPT, and other AI assistants
- **Type-Safe**: Built with Python type hints and Pydantic models
- **Async First**: High-performance async/await architecture
- **Rich CLI**: Beautiful terminal interface powered by Typer and Rich
- **Secure**: Session management, rate limiting, and permission controls

## 📦 Installation

### From Source (Development)

```bash
# Clone the repository
git clone https://github.com/yourusername/tmcp.git
cd tmcp

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"
```

### Using pip (Coming Soon)

```bash
pip install tmcp
```

## 🚀 Quick Start

### 1. Get Telegram API Credentials

1. Visit https://my.telegram.org
2. Log in with your phone number
3. Go to "API development tools"
4. Create an application to get `api_id` and `api_hash`

### 2. Configure Environment

Create a `.env` file:

```env
# Telegram API credentials
TELEGRAM_API_ID=your_api_id
TELEGRAM_API_HASH=your_api_hash
TELEGRAM_PHONE=+1234567890  # Optional

# MCP Server settings
MCP_SERVER_HOST=localhost
MCP_SERVER_PORT=3000
```

### 3. Authenticate with Telegram

```bash
tmcp auth
```

This will guide you through the authentication process.

### 4. Start the MCP Server

```bash
tmcp server
```

Or use stdio mode for Claude Desktop:

```bash
tmcp server --stdio
```

### 5. Configure Your AI Assistant

For Claude Desktop, add to your config:

```json
{
  "mcpServers": {
    "tmcp": {
      "command": "tmcp",
      "args": ["server", "--stdio"],
      "env": {
        "TELEGRAM_API_ID": "your_api_id",
        "TELEGRAM_API_HASH": "your_api_hash"
      }
    }
  }
}
```

## 🛠️ Development

### Project Structure

```
tmcp/
├── tmcp/
│   ├── cli/         # CLI commands and interface
│   ├── client/      # Telegram client wrapper
│   ├── server/      # MCP server implementation
│   └── tools/       # MCP tools for Telegram
├── tests/           # Test suite
├── docs/            # Documentation
└── scripts/         # Utility scripts
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=tmcp

# Run specific test file
pytest tests/test_client.py
```

### Code Quality

```bash
# Format code
black tmcp tests

# Lint code
ruff check tmcp tests

# Type checking
mypy tmcp
```

### Pre-commit Hooks

```bash
# Install pre-commit hooks
pre-commit install

# Run manually
pre-commit run --all-files
```

## 📚 Available MCP Tools

### Read Operations
- **ListDialogs**: Get list of all chats, groups, and channels
- **GetMessages**: Retrieve message history from specific chats
- **ListContacts**: Access user's Telegram contacts
- **GetMedia**: Download photos, videos, and documents

### Write Operations (with safeguards)
- **SendMessage**: Send text messages with confirmation
- **MarkAsRead**: Mark conversations as read

### Utility Operations
- **SearchMessages**: Search across all messages
- **GetUserInfo**: Get detailed user/chat information

## 🔒 Security & Privacy

- All sessions are encrypted and stored locally
- Rate limiting prevents API abuse
- Permission system for sensitive operations
- No message content is logged by default
- Supports multiple account sessions

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Development Setup

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests and linting
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **[@sparfenyuk](https://github.com/sparfenyuk)** for the original [mcp-telegram](https://github.com/sparfenyuk/mcp-telegram) project
- The [Telethon](https://github.com/LonamiWebs/Telethon) team for the excellent MTProto library
- The [MCP](https://modelcontextprotocol.io) team for the Model Context Protocol
- All contributors who help make this project better

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/tmcp/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/tmcp/discussions)
- **Documentation**: [Full Docs](https://github.com/yourusername/tmcp/wiki)

---

Built with ❤️ by the TMCP community