from typing import TYPE_CHECKING, Optional
import discord
from discord import app_commands
from discord.ext import commands

if TYPE_CHECKING:
    from bot import DiscordBot

class Moderation(commands.Cog, name="Moderación"):
    def __init__(self, bot: "DiscordBot") -> None:
        self.bot = bot

    @commands.hybrid_command(
        name="clear",
        aliases=["purge", "clean"],
        description="Elimina mensajes del canal"
    )
    @commands.has_permissions(manage_messages=True)
    @commands.bot_has_permissions(manage_messages=True)
    @app_commands.describe(
        cantidad="Número de mensajes a eliminar (1-100)",
        user="Eliminar solo mensajes de este usuario"
    )
    async def clear(
        self,
        ctx: commands.Context,
        cantidad: int,
        user: Optional[discord.Member] = None
    ) -> None:
        if not 1 <= cantidad <= 100:
            await ctx.send("La cantidad debe estar entre 1 y 100.", ephemeral=True)
            return

        def check(message: discord.Message) -> bool:
            if user:
                return message.author == user
            return True

        if ctx.interaction is None:
            await ctx.message.delete()

        deleted = await ctx.channel.purge(limit=cantidad, check=check)
        response = f"Se eliminaron {len(deleted)} mensaje(s)."
        if user:
            response += f" de {user.mention}"
        await ctx.send(response, delete_after=5)

    @commands.hybrid_command(
        name="kick",
        description="Expulsa a un usuario del servidor"
    )
    @commands.has_permissions(kick_members=True)
    @commands.bot_has_permissions(kick_members=True)
    @app_commands.describe(
        member="Usuario a expulsar",
        reason="Razón de la expulsión"
    )
    async def kick(
        self,
        ctx: commands.Context,
        member: discord.Member,
        *,
        reason: str = "No especificada"
    ) -> None:
        if member.top_role >= ctx.author.top_role:
            await ctx.send(
                "No puedes expulsar a alguien con un rol igual o superior al tuyo.",
                ephemeral=True
            )
            return
        if member.top_role >= ctx.guild.me.top_role:
            await ctx.send(
                "No puedo expulsar a alguien con un rol igual o superior al mío.",
                ephemeral=True
            )
            return
        try:
            embed = discord.Embed(
                title="Has sido expulsado",
                description=f"Servidor: **{ctx.guild.name}**",
                color=discord.Color.orange()
            )
            embed.add_field(name="Razón", value=reason)
            embed.add_field(name="Moderador", value=str(ctx.author))
            await member.send(embed=embed)
        except discord.Forbidden:
            pass
        await member.kick(reason=f"{ctx.author}: {reason}")
        embed = discord.Embed(
            title="Usuario expulsado",
            color=discord.Color.orange()
        )
        embed.add_field(name="Usuario", value=f"{member} ({member.id})")
        embed.add_field(name="Razón", value=reason)
        embed.add_field(name="Moderador", value=ctx.author.mention)
        await ctx.send(embed=embed)

    @commands.hybrid_command(
        name="ban",
        description="Banea a un usuario del servidor"
    )
    @commands.has_permissions(ban_members=True)
    @commands.bot_has_permissions(ban_members=True)
    @app_commands.describe(
        member="Usuario a banear",
        reason="Razón del ban",
        delete_days="Días de mensajes a eliminar (0-7)"
    )
    async def ban(
        self,
        ctx: commands.Context,
        member: discord.Member,
        delete_days: int = 0,
        *,
        reason: str = "No especificada"
    ) -> None:
        if not 0 <= delete_days <= 7:
            await ctx.send("delete_days debe estar entre 0 y 7.", ephemeral=True)
            return
        if member.top_role >= ctx.author.top_role:
            await ctx.send(
                "No puedes banear a alguien con un rol igual o superior al tuyo.",
                ephemeral=True
            )
            return
        if member.top_role >= ctx.guild.me.top_role:
            await ctx.send(
                "No puedo banear a alguien con un rol igual o superior al mío.",
                ephemeral=True
            )
            return
        try:
            embed = discord.Embed(
                title="Has sido baneado",
                description=f"Servidor: **{ctx.guild.name}**",
                color=discord.Color.red()
            )
            embed.add_field(name="Razón", value=reason)
            embed.add_field(name="Moderador", value=str(ctx.author))
            await member.send(embed=embed)
        except discord.Forbidden:
            pass
        await member.ban(
            reason=f"{ctx.author}: {reason}",
            delete_message_days=delete_days
        )
        embed = discord.Embed(
            title="Usuario baneado",
            color=discord.Color.red()
        )
        embed.add_field(name="Usuario", value=f"{member} ({member.id})")
        embed.add_field(name="Razón", value=reason)
        embed.add_field(name="Moderador", value=ctx.author.mention)
        await ctx.send(embed=embed)

    @commands.hybrid_command(
        name="unban",
        description="Desbanea a un usuario"
    )
    @commands.has_permissions(ban_members=True)
    @commands.bot_has_permissions(ban_members=True)
    @app_commands.describe(user_id="ID del usuario a desbanear")
    async def unban(self, ctx: commands.Context, user_id: str) -> None:
        try:
            user_id_int = int(user_id)
        except ValueError:
            await ctx.send("ID inválido. Debe ser un número.", ephemeral=True)
            return
        try:
            user = await self.bot.fetch_user(user_id_int)
            await ctx.guild.unban(user)
            embed = discord.Embed(
                title="Usuario desbaneado",
                color=discord.Color.green()
            )
            embed.add_field(name="Usuario", value=f"{user} ({user.id})")
            embed.add_field(name="Moderador", value=ctx.author.mention)
            await ctx.send(embed=embed)
        except discord.NotFound:
            await ctx.send("Usuario no encontrado o no está baneado.", ephemeral=True)

    @commands.hybrid_command(
        name="slowmode",
        description="Configura el modo lento del canal"
    )
    @commands.has_permissions(manage_channels=True)
    @commands.bot_has_permissions(manage_channels=True)
    @app_commands.describe(seconds="Segundos de espera (0 para desactivar, máx 21600)")
    async def slowmode(self, ctx: commands.Context, seconds: int) -> None:
        if not 0 <= seconds <= 21600:
            await ctx.send(
                "El valor debe estar entre 0 y 21600 segundos (6 horas).",
                ephemeral=True
            )
            return
        await ctx.channel.edit(slowmode_delay=seconds)
        if seconds == 0:
            await ctx.send("Modo lento desactivado.")
        else:
            await ctx.send(f"Modo lento configurado a {seconds} segundo(s).")

    @commands.hybrid_command(
        name="lock",
        description="Bloquea el canal actual"
    )
    @commands.has_permissions(manage_channels=True)
    @commands.bot_has_permissions(manage_channels=True)
    async def lock(self, ctx: commands.Context) -> None:
        overwrite = ctx.channel.overwrites_for(ctx.guild.default_role)
        overwrite.send_messages = False
        await ctx.channel.set_permissions(
            ctx.guild.default_role,
            overwrite=overwrite
        )
        await ctx.send("Canal bloqueado.")

    @commands.hybrid_command(
        name="unlock",
        description="Desbloquea el canal actual"
    )
    @commands.has_permissions(manage_channels=True)
    @commands.bot_has_permissions(manage_channels=True)
    async def unlock(self, ctx: commands.Context) -> None:
        overwrite = ctx.channel.overwrites_for(ctx.guild.default_role)
        overwrite.send_messages = None
        await ctx.channel.set_permissions(
            ctx.guild.default_role,
            overwrite=overwrite
        )
        await ctx.send("Canal desbloqueado.")

async def setup(bot: "DiscordBot") -> None:
    await bot.add_cog(Moderation(bot))
