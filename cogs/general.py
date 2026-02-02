import platform
from datetime import datetime
from typing import TYPE_CHECKING
import discord
from discord import app_commands
from discord.ext import commands

if TYPE_CHECKING:
    from bot import DiscordBot

class General(commands.Cog, name="General"):
    def __init__(self, bot: "DiscordBot") -> None:
        self.bot = bot

    @commands.hybrid_command(
        name="ping",
        description="Muestra la latencia del bot"
    )
    async def ping(self, ctx: commands.Context) -> None:
        latency = round(self.bot.latency * 1000)
        embed = discord.Embed(
            title="Pong!",
            color=discord.Color.green() if latency < 200 else discord.Color.red()
        )
        embed.add_field(name="Latencia", value=f"{latency}ms")
        embed.set_footer(text=f"Solicitado por {ctx.author}")
        await ctx.send(embed=embed)

    @commands.hybrid_command(
        name="info",
        aliases=["botinfo", "about"],
        description="Muestra información sobre el bot"
    )
    async def info(self, ctx: commands.Context) -> None:
        embed = discord.Embed(
            title=f"Sobre {self.bot.user.name}",
            color=discord.Color.blurple(),
            timestamp=datetime.utcnow()
        )
        embed.set_thumbnail(url=self.bot.user.display_avatar.url)
        embed.add_field(
            name="Desarrollador",
            value="Tu Nombre",
            inline=True
        )
        embed.add_field(
            name="Servidores",
            value=str(len(self.bot.guilds)),
            inline=True
        )
        embed.add_field(
            name="Usuarios",
            value=str(sum(g.member_count for g in self.bot.guilds)),
            inline=True
        )
        embed.add_field(
            name="Uptime",
            value=self.bot.uptime or "N/A",
            inline=True
        )
        embed.add_field(
            name="Python",
            value=platform.python_version(),
            inline=True
        )
        embed.add_field(
            name="Discord.py",
            value=discord.__version__,
            inline=True
        )
        embed.add_field(
            name="Enlaces",
            value=(
                "[GitHub](https://github.com/tu-usuario/tu-bot) | "
                "[Invitar](https://discord.com/oauth2/authorize) | "
                "[Soporte](https://discord.gg/tu-servidor)"
            ),
            inline=False
        )
        await ctx.send(embed=embed)

    @commands.hybrid_command(
        name="serverinfo",
        aliases=["server", "guild"],
        description="Muestra información del servidor"
    )
    @commands.guild_only()
    async def serverinfo(self, ctx: commands.Context) -> None:
        guild = ctx.guild
        embed = discord.Embed(
            title=guild.name,
            color=discord.Color.blurple(),
            timestamp=guild.created_at
        )
        if guild.icon:
            embed.set_thumbnail(url=guild.icon.url)
        embed.add_field(name="ID", value=guild.id, inline=True)
        embed.add_field(name="Dueño", value=guild.owner.mention, inline=True)
        embed.add_field(name="Miembros", value=guild.member_count, inline=True)
        text_channels = len(guild.text_channels)
        voice_channels = len(guild.voice_channels)
        embed.add_field(
            name="Canales",
            value=f"Texto: {text_channels} | Voz: {voice_channels}",
            inline=True
        )
        embed.add_field(name="Roles", value=len(guild.roles), inline=True)
        embed.add_field(name="Emojis", value=len(guild.emojis), inline=True)
        embed.set_footer(text="Servidor creado el")
        await ctx.send(embed=embed)

    @commands.hybrid_command(
        name="avatar",
        aliases=["av", "pfp"],
        description="Muestra el avatar de un usuario"
    )
    @app_commands.describe(user="Usuario del que quieres ver el avatar")
    async def avatar(
        self,
        ctx: commands.Context,
        user: discord.Member = None
    ) -> None:
        user = user or ctx.author
        embed = discord.Embed(
            title=f"Avatar de {user.display_name}",
            color=user.color
        )
        embed.set_image(url=user.display_avatar.url)
        embed.add_field(
            name="Enlaces",
            value=(
                f"[PNG]({user.display_avatar.with_format('png').url}) | "
                f"[JPG]({user.display_avatar.with_format('jpg').url}) | "
                f"[WEBP]({user.display_avatar.with_format('webp').url})"
            )
        )
        await ctx.send(embed=embed)

    @commands.hybrid_command(
        name="userinfo",
        aliases=["user", "whois"],
        description="Muestra información de un usuario"
    )
    @app_commands.describe(user="Usuario del que quieres ver información")
    async def userinfo(
        self,
        ctx: commands.Context,
        user: discord.Member = None
    ) -> None:
        user = user or ctx.author
        embed = discord.Embed(
            title=f"Información de {user}",
            color=user.color,
            timestamp=datetime.utcnow()
        )
        embed.set_thumbnail(url=user.display_avatar.url)
        embed.add_field(name="ID", value=user.id, inline=True)
        embed.add_field(name="Apodo", value=user.nick or "Ninguno", inline=True)
        embed.add_field(name="Bot", value="Sí" if user.bot else "No", inline=True)
        embed.add_field(
            name="Cuenta creada",
            value=discord.utils.format_dt(user.created_at, "R"),
            inline=True
        )
        embed.add_field(
            name="Se unió",
            value=discord.utils.format_dt(user.joined_at, "R"),
            inline=True
        )
        roles = [role.mention for role in user.roles[1:]]
        if roles:
            embed.add_field(
                name=f"Roles [{len(roles)}]",
                value=" ".join(roles[:10]) + ("..." if len(roles) > 10 else ""),
                inline=False
            )
        await ctx.send(embed=embed)

async def setup(bot: "DiscordBot") -> None:
    await bot.add_cog(General(bot))
