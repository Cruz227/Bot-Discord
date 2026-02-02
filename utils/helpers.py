from datetime import timedelta
from typing import Any, Callable, Optional
import discord
from discord.ext import commands

def format_timedelta(delta: timedelta) -> str:
    total_seconds = int(delta.total_seconds())
    days, remainder = divmod(total_seconds, 86400)
    hours, remainder = divmod(remainder, 3600)
    minutes, seconds = divmod(remainder, 60)
    parts = []
    if days:
        parts.append(f"{days}d")
    if hours:
        parts.append(f"{hours}h")
    if minutes:
        parts.append(f"{minutes}m")
    if seconds or not parts:
        parts.append(f"{seconds}s")
    return " ".join(parts)

class ConfirmView(discord.ui.View):
    def __init__(
        self,
        user: discord.User,
        timeout: float = 30.0
    ) -> None:
        super().__init__(timeout=timeout)
        self.value: Optional[bool] = None
        self.user = user

    async def interaction_check(
        self,
        interaction: discord.Interaction
    ) -> bool:
        if interaction.user.id != self.user.id:
            await interaction.response.send_message(
                "No puedes usar estos botones.",
                ephemeral=True
            )
            return False
        return True

    @discord.ui.button(
        label="Confirmar",
        style=discord.ButtonStyle.success,
        emoji="✓"
    )
    async def confirm(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ) -> None:
        self.value = True
        await interaction.response.defer()
        self.stop()

    @discord.ui.button(
        label="Cancelar",
        style=discord.ButtonStyle.danger,
        emoji="✗"
    )
    async def cancel(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ) -> None:
        self.value = False
        await interaction.response.defer()
        self.stop()

class Paginator(discord.ui.View):
    def __init__(
        self,
        pages: list[discord.Embed],
        user: discord.User,
        timeout: float = 60.0
    ) -> None:
        super().__init__(timeout=timeout)
        self.pages = pages
        self.current_page = 0
        self.user = user
        self.message: Optional[discord.Message] = None
        self._update_buttons()

    def _update_buttons(self) -> None:
        self.first_button.disabled = self.current_page == 0
        self.prev_button.disabled = self.current_page == 0
        self.next_button.disabled = self.current_page >= len(self.pages) - 1
        self.last_button.disabled = self.current_page >= len(self.pages) - 1

    async def interaction_check(
        self,
        interaction: discord.Interaction
    ) -> bool:
        if interaction.user.id != self.user.id:
            await interaction.response.send_message(
                "No puedes usar estos botones.",
                ephemeral=True
            )
            return False
        return True

    async def _update_page(self, interaction: discord.Interaction) -> None:
        self._update_buttons()
        embed = self.pages[self.current_page]
        embed.set_footer(text=f"Página {self.current_page + 1}/{len(self.pages)}")
        await interaction.response.edit_message(embed=embed, view=self)

    @discord.ui.button(label="⏪", style=discord.ButtonStyle.secondary)
    async def first_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ) -> None:
        self.current_page = 0
        await self._update_page(interaction)

    @discord.ui.button(label="◀", style=discord.ButtonStyle.primary)
    async def prev_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ) -> None:
        self.current_page = max(0, self.current_page - 1)
        await self._update_page(interaction)

    @discord.ui.button(label="▶", style=discord.ButtonStyle.primary)
    async def next_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ) -> None:
        self.current_page = min(len(self.pages) - 1, self.current_page + 1)
        await self._update_page(interaction)

    @discord.ui.button(label="⏩", style=discord.ButtonStyle.secondary)
    async def last_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ) -> None:
        self.current_page = len(self.pages) - 1
        await self._update_page(interaction)

    @discord.ui.button(label="🗑️", style=discord.ButtonStyle.danger)
    async def delete_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ) -> None:
        await interaction.message.delete()
        self.stop()

async def send_paginated(
    ctx: commands.Context,
    pages: list[discord.Embed]
) -> discord.Message:
    if not pages:
        raise ValueError("Se requiere al menos una página")
    if len(pages) == 1:
        return await ctx.send(embed=pages[0])
    view = Paginator(pages, ctx.author)
    pages[0].set_footer(text=f"Página 1/{len(pages)}")
    message = await ctx.send(embed=pages[0], view=view)
    view.message = message
    return message
