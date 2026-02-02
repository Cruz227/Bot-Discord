import os
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).parent / '.env'
load_dotenv(dotenv_path=env_path)

class Config:
    TOKEN: str = os.getenv('DISCORD_TOKEN', '')
    PREFIX: str = os.getenv('BOT_PREFIX', '!')

    _owner_id_str = os.getenv('OWNER_ID', '0')
    try:
        OWNER_ID: int = int(_owner_id_str)
    except (ValueError, TypeError):
        OWNER_ID: int = 0

    TEST_GUILD_IDS: list[int] = [
        int(guild_id.strip())
        for guild_id in os.getenv('TEST_GUILD_IDS', '').split(',')
        if guild_id.strip().isdigit()
    ]

    DATABASE_URL: str = os.getenv('DATABASE_URL', 'sqlite:///bot.db')
    DEBUG: bool = os.getenv('DEBUG', 'False').lower() in ('true', '1', 'yes')
    COGS_DIR: Path = Path(__file__).parent / 'cogs'

    @classmethod
    def validate(cls) -> bool:
        return bool(cls.TOKEN)

    @classmethod
    def get_cogs(cls) -> list[str]:
        cogs = []
        if cls.COGS_DIR.exists():
            for file in cls.COGS_DIR.glob('*.py'):
                if not file.name.startswith('_'):
                    cogs.append(f'cogs.{file.stem}')
        return cogs
