import asyncio
import logging
import sys
from bot import DiscordBot
from config import Config

def setup_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s | %(levelname)-8s | %(name)-20s | %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S',
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler('bot.log', encoding='utf-8')
        ]
    )

    logging.getLogger('discord').setLevel(logging.WARNING)
    logging.getLogger('discord.http').setLevel(logging.WARNING)

async def main() -> None:
    setup_logging()
    logger = logging.getLogger(__name__)

    if not Config.TOKEN:
        logger.error("TOKEN no encontrado. Configura la variable DISCORD_TOKEN en .env")
        sys.exit(1)

    bot = DiscordBot()

    try:
        logger.info("Iniciando el bot...")
        await bot.start(Config.TOKEN)
    except KeyboardInterrupt:
        logger.info("Interrupción del usuario detectada")
    except Exception as e:
        logger.exception(f"Error fatal: {e}")
    finally:
        if not bot.is_closed():
            await bot.close()
        logger.info("Bot cerrado correctamente")

if __name__ == "__main__":
    asyncio.run(main())
