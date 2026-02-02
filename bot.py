import logging
from datetime import datetime
from typing import Optional
import discord
from discord.ext import commands
from config import Config

class DiscordBot(commands.Bot):
    def __init__(self) -> None:
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True

        super().__init__(
            command_prefix=self._get_prefix,
            intents=intents,
            help_command=commands.DefaultHelpCommand(
                no_category='General'
            ),
            activity=discord.Activity(
                type=discord.ActivityType.watching,
                name=f"{Config.PREFIX}help"
            ),
            status=discord.Status.online
        )

        self.start_time: Optional[datetime] = None
        self.logger = logging.getLogger(self.__class__.__name__)

    async def _get_prefix(
        self,
        bot: commands.Bot,
        message: discord.Message
    ) -> list[str]:
        prefixes = [Config.PREFIX]
        return commands.when_mentioned_or(*prefixes)(bot, message)

    async def setup_hook(self) -> None:
        self.logger.info("Ejecutando setup_hook...")
        await self._load_cogs()

        try:
            if Config.TEST_GUILD_IDS:
                for guild_id in Config.TEST_GUILD_IDS:
                    try:
                        guild = discord.Object(id=guild_id)
                        self.tree.copy_global_to(guild=guild)
                        await self.tree.sync(guild=guild)
                        self.logger.info(f"Comandos sincronizados en guild {guild_id}")
                    except discord.Forbidden:
                        self.logger.error(f"Falta de acceso (Forbidden) para sincronizar en guild {guild_id}")
                    except Exception as e:
                        self.logger.error(f"Error sincronizando en guild {guild_id}: {e}")
            else:
                await self.tree.sync()
                self.logger.info("Comandos sincronizados globalmente")
        except Exception as e:
            self.logger.error(f"Error general en la sincronización de comandos: {e}")

    async def _load_cogs(self) -> None:
        cogs = Config.get_cogs()
        for cog in cogs:
            try:
                await self.load_extension(cog)
                self.logger.info(f"Cog cargado: {cog}")
            except Exception as e:
                self.logger.error(f"Error cargando {cog}: {e}")

    async def on_ready(self) -> None:
        self.start_time = datetime.utcnow()
        self.logger.info(f"Bot conectado como: {self.user} (ID: {self.user.id})")
        self.logger.info(f"Conectado a {len(self.guilds)} servidor(es)")
        self.logger.info(f"Prefijo: {Config.PREFIX}")
        self.logger.info("-" * 50)

    async def on_command_error(
        self,
        ctx: commands.Context,
        error: commands.CommandError
    ) -> None:
        if isinstance(error, commands.CommandNotFound):
            return

        if isinstance(error, commands.MissingPermissions):
            await ctx.send(
                f"No tienes permisos para usar este comando.",
                delete_after=10
            )
            return

        if isinstance(error, commands.MissingRequiredArgument):
            await ctx.send(
                f"Falta el argumento: `{error.param.name}`\n"
                f"Usa `{Config.PREFIX}help {ctx.command}` para más información.",
                delete_after=15
            )
            return

        if isinstance(error, commands.BadArgument):
            await ctx.send(
                f"Argumento inválido. Verifica los datos ingresados.",
                delete_after=10
            )
            return

        if isinstance(error, commands.CommandOnCooldown):
            await ctx.send(
                f"Comando en cooldown. Intenta en {error.retry_after:.1f}s",
                delete_after=5
            )
            return

        self.logger.error(f"Error en comando {ctx.command}: {error}")
        await ctx.send(
            "Ocurrió un error inesperado. El equipo ha sido notificado.",
            delete_after=10
        )

    @property
    def uptime(self) -> Optional[str]:
        if not self.start_time:
            return None

        delta = datetime.utcnow() - self.start_time
        hours, remainder = divmod(int(delta.total_seconds()), 3600)
        minutes, seconds = divmod(remainder, 60)
        days, hours = divmod(hours, 24)

        if days:
            return f"{days}d {hours}h {minutes}m"
        elif hours:
            return f"{hours}h {minutes}m {seconds}s"
        else:
            return f"{minutes}m {seconds}s"
