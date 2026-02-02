import random
from typing import TYPE_CHECKING
import discord
from discord import app_commands
from discord.ext import commands

if TYPE_CHECKING:
    from bot import DiscordBot

class Fun(commands.Cog, name="Diversión"):
    def __init__(self, bot: "DiscordBot") -> None:
        self.bot = bot
        self.eight_ball_responses = [
            "Sí, definitivamente.",
            "Sin duda alguna.",
            "Puedes confiar en ello.",
            "Absolutamente sí.",
            "Las señales apuntan a que sí.",
            "Pregunta de nuevo más tarde.",
            "No puedo predecirlo ahora.",
            "Concéntrate y pregunta de nuevo.",
            "Es difícil de decir.",
            "No cuentes con ello.",
            "Mi respuesta es no.",
            "Las perspectivas no son buenas.",
            "Muy dudoso.",
            "No, definitivamente no."
        ]

    @commands.hybrid_command(
        name="8ball",
        aliases=["bola8", "pregunta"],
        description="Pregúntale a la bola 8 mágica"
    )
    @app_commands.describe(pregunta="Tu pregunta para la bola 8")
    async def eight_ball(self, ctx: commands.Context, *, pregunta: str) -> None:
        response = random.choice(self.eight_ball_responses)
        embed = discord.Embed(
            title="Bola 8 Mágica",
            color=discord.Color.purple()
        )
        embed.add_field(name="Pregunta", value=pregunta, inline=False)
        embed.add_field(name="Respuesta", value=f"*{response}*", inline=False)
        embed.set_thumbnail(
            url="https://upload.wikimedia.org/wikipedia/commons/e/eb/Magic_eight_ball.png"
        )
        await ctx.send(embed=embed)

    @commands.hybrid_command(
        name="dado",
        aliases=["roll", "dice"],
        description="Lanza un dado"
    )
    @app_commands.describe(dados="Formato: NdX (ej: 2d6 para 2 dados de 6 caras)")
    async def dado(self, ctx: commands.Context, dados: str = "1d6") -> None:
        try:
            partes = dados.lower().split('d')
            if len(partes) != 2:
                raise ValueError()
            cantidad = int(partes[0]) if partes[0] else 1
            caras = int(partes[1])
            if not 1 <= cantidad <= 100:
                await ctx.send("Puedes lanzar entre 1 y 100 dados.", ephemeral=True)
                return
            if not 2 <= caras <= 1000:
                await ctx.send("Los dados deben tener entre 2 y 1000 caras.", ephemeral=True)
                return
        except (ValueError, IndexError):
            await ctx.send(
                "Formato inválido. Usa NdX (ejemplo: 2d6 para 2 dados de 6 caras).",
                ephemeral=True
            )
            return

        resultados = [random.randint(1, caras) for _ in range(cantidad)]
        total = sum(resultados)
        embed = discord.Embed(
            title="Lanzamiento de dados",
            color=discord.Color.gold()
        )
        embed.add_field(name="Dados", value=dados, inline=True)
        embed.add_field(name="Total", value=str(total), inline=True)
        if cantidad > 1:
            resultados_str = ", ".join(str(r) for r in resultados)
            if len(resultados_str) > 1000:
                resultados_str = resultados_str[:1000] + "..."
            embed.add_field(name="Resultados", value=resultados_str, inline=False)
        await ctx.send(embed=embed)

    @commands.hybrid_command(
        name="coinflip",
        aliases=["moneda", "flip"],
        description="Lanza una moneda"
    )
    async def coinflip(self, ctx: commands.Context) -> None:
        resultado = random.choice(["Cara", "Cruz"])
        embed = discord.Embed(
            title="Lanzamiento de moneda",
            description=f"La moneda cayó en: **{resultado}**",
            color=discord.Color.gold()
        )
        await ctx.send(embed=embed)

    @commands.hybrid_command(
        name="elegir",
        aliases=["choose", "pick"],
        description="Elige entre varias opciones"
    )
    @app_commands.describe(opciones="Opciones separadas por comas")
    async def elegir(self, ctx: commands.Context, *, opciones: str) -> None:
        lista_opciones = [op.strip() for op in opciones.split(',') if op.strip()]
        if len(lista_opciones) < 2:
            await ctx.send(
                "Proporciona al menos 2 opciones separadas por comas.",
                ephemeral=True
            )
            return
        eleccion = random.choice(lista_opciones)
        embed = discord.Embed(
            title="Elección aleatoria",
            color=discord.Color.blue()
        )
        embed.add_field(
            name="Opciones",
            value="\n".join(f"• {op}" for op in lista_opciones),
            inline=False
        )
        embed.add_field(name="Mi elección", value=f"**{eleccion}**", inline=False)
        await ctx.send(embed=embed)

    @commands.hybrid_command(
        name="rps",
        aliases=["ppt", "piedrapapeltijera"],
        description="Juega piedra, papel o tijera"
    )
    @app_commands.describe(eleccion="Tu elección: piedra, papel o tijera")
    @app_commands.choices(eleccion=[
        app_commands.Choice(name="Piedra", value="piedra"),
        app_commands.Choice(name="Papel", value="papel"),
        app_commands.Choice(name="Tijera", value="tijera")
    ])
    async def rps(self, ctx: commands.Context, eleccion: str) -> None:
        opciones = ["piedra", "papel", "tijera"]
        emojis = {"piedra": "🪨", "papel": "📄", "tijera": "✂️"}
        eleccion = eleccion.lower()
        if eleccion not in opciones:
            await ctx.send(
                "Elige: piedra, papel o tijera",
                ephemeral=True
            )
            return
        bot_eleccion = random.choice(opciones)
        if eleccion == bot_eleccion:
            resultado = "Empate"
            color = discord.Color.gold()
        elif (
            (eleccion == "piedra" and bot_eleccion == "tijera") or
            (eleccion == "papel" and bot_eleccion == "piedra") or
            (eleccion == "tijera" and bot_eleccion == "papel")
        ):
            resultado = "¡Ganaste!"
            color = discord.Color.green()
        else:
            resultado = "¡Perdiste!"
            color = discord.Color.red()
        embed = discord.Embed(
            title="Piedra, Papel, Tijera",
            description=f"**{resultado}**",
            color=color
        )
        embed.add_field(
            name="Tu elección",
            value=f"{emojis[eleccion]} {eleccion.capitalize()}",
            inline=True
        )
        embed.add_field(
            name="Mi elección",
            value=f"{emojis[bot_eleccion]} {bot_eleccion.capitalize()}",
            inline=True
        )
        await ctx.send(embed=embed)

    @commands.hybrid_command(
        name="say",
        aliases=["decir", "echo"],
        description="El bot repite tu mensaje"
    )
    @app_commands.describe(mensaje="El mensaje que el bot repetirá")
    async def say(self, ctx: commands.Context, *, mensaje: str) -> None:
        if ctx.interaction is None:
            try:
                await ctx.message.delete()
            except discord.Forbidden:
                pass
        allowed_mentions = discord.AllowedMentions(
            everyone=False,
            roles=False,
            users=True
        )
        await ctx.send(mensaje, allowed_mentions=allowed_mentions)


async def setup(bot: "DiscordBot") -> None:
    await bot.add_cog(Fun(bot))
