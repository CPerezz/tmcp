# TMCP Testing Guide

## Prerequisites

Before testing with real Telegram data, you need:

1. **Telegram API Credentials**
   - Go to https://my.telegram.org
   - Log in with your phone number
   - Go to "API development tools"
   - Create an application to get:
     - `api_id` (a number)
     - `api_hash` (a string)


### 1. Test MCP Server (No Auth Required)

```bash
# Run the test script
python test_server.py

# Or test server startup (will fail without auth but shows it works)
python -m tmcp server --stdio
# Press Ctrl+C to exit
```

### 2. Telegram Authentication Test

**Option A: Using Environment Variables**

Create a `.env` file:
```env
TELEGRAM_API_ID=your_api_id_here
TELEGRAM_API_HASH=your_api_hash_here
TELEGRAM_PHONE=+1234567890  # Optional
```

Then run:
```bash
python -m tmcp auth
```

**Option B: Using Command Line Arguments**

```bash
python -m tmcp auth \
  --api-id="YOUR_API_ID" \
  --api-hash="YOUR_API_HASH" \
  --phone="+1234567890"
```

You'll be prompted to:
1. Enter the verification code sent to your Telegram app/SMS
2. Enter your 2FA password (if enabled)

### 3. Test Telegram Tools (Requires Auth)

After successful authentication:

```bash
# List your Telegram dialogs/chats
python -m tmcp call-tool ListDialogs

# List only unread chats
python -m tmcp call-tool ListDialogs --args '{"unread": true}'

# Get messages from a specific chat (need dialog_id from ListDialogs)
python -m tmcp call-tool ListMessages --args '{"dialog_id": 123456789}'

# Get last 10 messages from a chat
python -m tmcp call-tool ListMessages --args '{"dialog_id": 123456789, "limit": 10}'
```

### 5. Test MCP Server for Claude Desktop

**Step 1: Configure Claude Desktop**

Add to your Claude Desktop configuration file:

**macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
**Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "tmcp": {
      "command": "python",
      "args": ["-m", "tmcp", "server", "--stdio"],
      "cwd": "/Users/yourusername/dev/tmcp",
      "env": {
        "TELEGRAM_API_ID": "your_api_id",
        "TELEGRAM_API_HASH": "your_api_hash"
      }
    }
  }
}
```

**Step 2: Restart Claude Desktop**

**Step 3: In Claude, you can ask:**
- "Can you list my Telegram chats?"
- "Show me unread messages"
- "Get messages from [chat name]"

### 6. Test Logout

```bash
# Logout from current session
python -m tmcp logout

# Logout from a specific session
python -m tmcp logout --session="work"
```

## Testing Without Real Credentials

If you don't want to use real Telegram credentials yet, you can still test:

1. **Server functionality**: `python test_server.py`
2. **CLI structure**: All commands with `--help`
3. **MCP tool schemas**: `python -m tmcp list-tools`

## Troubleshooting

### ImportError: cannot import name 'VERSION'
```bash
# Clear Python cache
rm -rf tmcp/__pycache__ tmcp/*/__pycache__

# Reinstall package
uv pip install -e . --force-reinstall
```

### Session Already Exists
```bash
# Remove old session files
rm -rf ~/.tmcp/sessions/*

# Or use a different session name
python -m tmcp auth --session="test"
```

### Authentication Failed
- Verify your API credentials are correct
- Check your phone number format includes country code
- Ensure you have internet connectivity
- Try logging out and back in

## Security Notes

⚠️ **Never share or commit**:
- Your `api_id` and `api_hash`
- Session files (`.session` files)
- Your `.env` file with credentials
- Your phone number

✅ **Safe to share**:
- Error messages (without sensitive data)
- Tool schemas and descriptions
- CLI command outputs (without personal data)