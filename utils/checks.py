from typing import Callable, TypeVar
import discord
from discord.ext import commands
from config import Config

T = TypeVar('T')

def is_owner() -> Callable[[T], T]:
    async def predicate(ctx: commands.Context) -> bool:
        if Config.OWNER_ID and ctx.author.id == Config.OWNER_ID:
            return True
        return await ctx.bot.is_owner(ctx.author)
    return commands.check(predicate)

def is_admin() -> Callable[[T], T]:
    async def predicate(ctx: commands.Context) -> bool:
        if not ctx.guild:
            return False
        if ctx.author.id == ctx.guild.owner_id:
            return True
        return ctx.author.guild_permissions.administrator
    return commands.check(predicate)

def is_moderator() -> Callable[[T], T]:
    async def predicate(ctx: commands.Context) -> bool:
        if not ctx.guild:
            return False
        if ctx.author.id == ctx.guild.owner_id:
            return True
        perms = ctx.author.guild_permissions
        return any([
            perms.administrator,
            perms.manage_guild,
            perms.kick_members,
            perms.ban_members,
            perms.manage_messages
        ])
    return commands.check(predicate)

def in_voice_channel() -> Callable[[T], T]:
    async def predicate(ctx: commands.Context) -> bool:
        if not ctx.author.voice or not ctx.author.voice.channel:
            raise commands.CheckFailure(
                "Debes estar en un canal de voz para usar este comando."
            )
        return True
    return commands.check(predicate)

def bot_has_voice_permissions() -> Callable[[T], T]:
    async def predicate(ctx: commands.Context) -> bool:
        if not ctx.author.voice:
            return False
        channel = ctx.author.voice.channel
        permissions = channel.permissions_for(ctx.guild.me)
        if not permissions.connect:
            raise commands.BotMissingPermissions(['connect'])
        if not permissions.speak:
            raise commands.BotMissingPermissions(['speak'])
        return True
    return commands.check(predicate)

def cooldown_with_bypass(
    rate: int,
    per: float,
    type: commands.BucketType = commands.BucketType.user
) -> Callable[[T], T]:
    async def predicate(ctx: commands.Context) -> bool:
        if await ctx.bot.is_owner(ctx.author):
            return True
        bucket = ctx.command._buckets.get_bucket(ctx.message)
        retry_after = bucket.update_rate_limit()
        if retry_after:
            raise commands.CommandOnCooldown(bucket, retry_after, type)
        return True
    return commands.check(predicate)
