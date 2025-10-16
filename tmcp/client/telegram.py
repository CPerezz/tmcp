"""Telegram client wrapper for tmcp."""

from __future__ import annotations

from functools import cache
from getpass import getpass
from pathlib import Path
from typing import Optional

from pydantic_settings import BaseSettings
from telethon import TelegramClient  # type: ignore[import-untyped]
from telethon.errors.rpcerrorlist import SessionPasswordNeededError  # type: ignore[import-untyped]
from telethon.tl.types import User  # type: ignore[import-untyped]


class TelegramSettings(BaseSettings):
    """Telegram API settings from environment variables."""

    api_id: str
    api_hash: str
    phone: Optional[str] = None

    class Config:
        env_prefix = "TELEGRAM_"
        env_file = ".env"


async def connect_to_telegram(
    api_id: str,
    api_hash: str,
    phone_number: str,
    session_name: str = "default",
) -> None:
    """Connect and authenticate with Telegram."""
    user_session = create_client(
        api_id=api_id,
        api_hash=api_hash,
        session_name=session_name,
    )
    await user_session.connect()

    result = await user_session.send_code_request(phone_number)
    code = input("Enter login code: ")
    try:
        await user_session.sign_in(
            phone=phone_number,
            code=code,
            phone_code_hash=result.phone_code_hash,
        )
    except SessionPasswordNeededError:
        password = getpass("Enter 2FA password: ")
        await user_session.sign_in(password=password)

    user = await user_session.get_me()
    if isinstance(user, User):
        print(f"Hey {user.username}! You are connected!")
    else:
        print("Connected!")
    print("You can now use the tmcp server.")


async def logout_from_telegram(session_name: str = "default") -> None:
    """Logout from Telegram and clear session."""
    user_session = create_client(session_name=session_name)
    await user_session.connect()
    await user_session.log_out()
    print("You are now logged out from Telegram.")


@cache
def create_client(
    api_id: str | None = None,
    api_hash: str | None = None,
    session_name: str = "default",
) -> TelegramClient:
    """Create or get cached Telegram client instance."""
    if api_id is not None and api_hash is not None:
        config = TelegramSettings(api_id=api_id, api_hash=api_hash)
    else:
        config = TelegramSettings()

    # Use ~/.tmcp/sessions for session storage
    session_dir = Path.home() / ".tmcp" / "sessions"
    session_dir.mkdir(parents=True, exist_ok=True)

    session_file = session_dir / f"tmcp_{session_name}"

    return TelegramClient(
        str(session_file),
        config.api_id,
        config.api_hash,
        base_logger="telethon",
    )