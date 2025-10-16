# Telegram Session Persistence in TMCP

## How Sessions Work

When you authenticate with `tmcp auth`, the following happens:

### 1. **Session Creation**
- A session file is created at `~/.tmcp/sessions/tmcp_{session_name}`
- Default session name is "default", so file is `~/.tmcp/sessions/tmcp_default`
- This file contains your authorization data encrypted by Telethon

### 2. **What Gets Stored**
The session file stores:
- Authorization key for Telegram's MTProto protocol
- Server connection details
- Your user ID and access hash
- **NOT your API credentials** (api_id/api_hash are not stored)

### 3. **Session Persistence**
- **The session remains valid indefinitely** until you explicitly log out
- You don't need to re-authenticate each time you run tmcp
- The session survives:
  - Process termination (Ctrl+C, kill, crashes)
  - System restarts
  - tmcp updates

### 4. **No Automatic Logout**
- **Killing the process does NOT log you out**
- **Closing the terminal does NOT log you out**
- **System crashes do NOT log you out**
- Session remains active on Telegram's servers

## Security Implications

### Session File Security
```bash
# Session file location
~/.tmcp/sessions/tmcp_default

# File contains encrypted auth data
# Anyone with this file can access your Telegram account
```

### When You're Logged In
- Your Telegram account shows an active session for "tmcp"
- You can see active sessions in Telegram: Settings → Privacy and Security → Active Sessions
- The session appears as a "Bot" or "API" connection

## How to Manage Sessions

### Manual Logout
```bash
# Proper logout - terminates session on Telegram's servers
tmcp logout

# For specific session
tmcp logout --session=work
```

### Check Active Sessions
```bash
# List session files (local)
ls ~/.tmcp/sessions/

# Check active sessions on Telegram
# Go to Telegram app → Settings → Privacy and Security → Active Sessions
```

### Remove Session Files
```bash
# Remove local session file (doesn't log out from Telegram!)
rm ~/.tmcp/sessions/tmcp_default

# This only removes local file - session may still be active on Telegram
# Always use `tmcp logout` for proper logout
```

## Multiple Sessions

You can maintain multiple sessions for different purposes:

```bash
# Personal account
tmcp auth --session=personal

# Work account
tmcp auth --session=work --phone=+1234567890

# Use specific session with server
tmcp server --session=work
```

## Session Lifecycle

```mermaid
graph TD
    A[tmcp auth] --> B[Enter credentials]
    B --> C[Session file created]
    C --> D[Session active on Telegram]
    D --> E{How to end?}
    E -->|tmcp logout| F[Session terminated properly]
    E -->|Delete file| G[Local file gone, session still active on Telegram]
    E -->|Kill process| H[Session remains active]
    E -->|System crash| I[Session remains active]
    F --> J[Need to auth again]
    G --> K[Need new auth, old session orphaned]
    H --> D
    I --> D
```

## Best Practices

1. **Always use `tmcp logout`** when you want to end a session
2. **Protect session files** - they grant access to your account
3. **Review active sessions** periodically in Telegram app
4. **Use different session names** for different environments
5. **Don't share session files** - they're like passwords

## What Happens When Process is Killed?

When you kill the tmcp process (Ctrl+C, kill, crash):

1. **Nothing happens to your authentication**
2. Session file remains intact
3. You're still logged in to Telegram
4. Next time you run tmcp, it uses the existing session
5. No re-authentication needed

This is by design - it allows:
- Quick restarts without re-auth
- Resilience to crashes
- Multiple tools to share the same session
- Long-running services without re-auth

## Security Recommendations

1. **Set appropriate file permissions**:
   ```bash
   chmod 600 ~/.tmcp/sessions/*
   ```

2. **Regularly review active sessions** in Telegram app

3. **Use `tmcp logout` before**:
   - Uninstalling tmcp
   - Deleting project
   - Switching accounts
   - Sharing computer

4. **Consider using different sessions** for:
   - Development vs production
   - Personal vs work accounts
   - Different security contexts