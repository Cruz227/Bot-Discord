import aiohttp
import discord
from discord import app_commands
from discord.ext import commands
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from bot import DiscordBot

class Social(commands.Cog, name="Social"):
    def __init__(self, bot: "DiscordBot") -> None:
        self.bot = bot
        self.session: Optional[aiohttp.ClientSession] = None
        self.api_url = "https://nekos.life/api/v2/img/"

    async def cog_unload(self) -> None:
        if self.session:
            await self.session.close()

    async def get_session(self) -> aiohttp.ClientSession:
        if self.session is None or self.session.closed:
            self.session = aiohttp.ClientSession()
        return self.session

    async def _get_reaction_gif(self, endpoint: str) -> Optional[str]:
        session = await self.get_session()
        try:
            async with session.get(f"{self.api_url}{endpoint}") as response:
                if response.status == 200:
                    data = await response.json()
                    return data.get("url")
        except Exception as e:
            self.bot.logger.error(f"Error obteniendo GIF de {endpoint}: {e}")
        return None

    async def _send_reaction_embed(self, ctx: commands.Context, user: discord.Member, action: str, endpoint: str, self_msg: str, other_msg: str):
        gif_url = await self._get_reaction_gif(endpoint)
        if not gif_url:
            return await ctx.send(f"Lo siento, no pude obtener un GIF en este momento. ¡Pero te mando un {action} virtual! ❤️")
        if user == ctx.author:
            description = self_msg.format(author=ctx.author.mention)
        else:
            description = other_msg.format(author=ctx.author.mention, user=user.mention)
        embed = discord.Embed(
            description=description,
            color=discord.Color.random()
        )
        embed.set_image(url=gif_url)
        await ctx.send(embed=embed)

    @commands.hybrid_command(name="hug", description="Dale un abrazo a alguien")
    @app_commands.describe(user="A quién quieres abrazar")
    async def hug(self, ctx: commands.Context, user: discord.Member = None):
        user = user or ctx.author
        await self._send_reaction_embed(
            ctx, user, "abrazo", "hug",
            "{author} se está dando un abrazo a sí mismo... ¡Qué tierno!",
            "{author} le dio un gran abrazo a {user} ❤️"
        )

    @commands.hybrid_command(name="pat", description="Acaricia la cabeza de alguien")
    @app_commands.describe(user="A quién quieres acariciar")
    async def pat(self, ctx: commands.Context, user: discord.Member = None):
        user = user or ctx.author
        await self._send_reaction_embed(
            ctx, user, "cariño", "pat",
            "{author} se acaricia la cabeza a sí mismo.",
            "{author} acaricia a {user} ✨"
        )

    @commands.hybrid_command(name="kiss", description="Dale un beso a alguien")
    @app_commands.describe(user="A quién quieres besar")
    async def kiss(self, ctx: commands.Context, user: discord.Member = None):
        user = user or ctx.author
        await self._send_reaction_embed(
            ctx, user, "beso", "kiss",
            "{author} se dio un beso en el espejo... 🤔",
            "{author} le dio un beso a {user} 💋"
        )

    @commands.hybrid_command(name="slap", description="Dale una bofetada a alguien")
    @app_commands.describe(user="A quién quieres abofetear")
    async def slap(self, ctx: commands.Context, user: discord.Member):
        await self._send_reaction_embed(
            ctx, user, "bofetada", "slap",
            "{author} se abofeteó a sí mismo... ¿Estás bien?",
            "{author} le dio una bofetada a {user} 💢"
        )

    @commands.hybrid_command(name="feed", description="Dale de comer a alguien")
    @app_commands.describe(user="A quién quieres alimentar")
    async def feed(self, ctx: commands.Context, user: discord.Member = None):
        user = user or ctx.author
        await self._send_reaction_embed(
            ctx, user, "comida", "feed",
            "{author} está comiendo algo delicioso.",
            "{author} está alimentando a {user} 🍔"
        )

async def setup(bot: "DiscordBot") -> None:
    await bot.add_cog(Social(bot))
