import discord
from discord.ext import commands, tasks
import asyncio
from datetime import datetime
from config import Config
from webhook_sender import DiscordWebhookSender

class DiscordBot:
    """Discordボットのメインクラス"""
    
    def __init__(self):
        """ボットの初期化"""
        # ボットの設定
        intents = discord.Intents.default()
        intents.message_content = True
        intents.guilds = True
        
        self.bot = commands.Bot(
            command_prefix='!',
            intents=intents,
            help_command=None
        )
        
        # webhook送信クラスを初期化
        self.webhook_sender = DiscordWebhookSender()
        
        # イベントハンドラーを設定
        self.setup_events()
        
        # コマンドを設定
        self.setup_commands()
        
        # 定期通知タスクを設定
        self.notification_task.start()
    
    def setup_events(self):
        """イベントハンドラーを設定"""
        
        @self.bot.event
        async def on_ready():
            """ボットが起動した時の処理"""
            print(f"🤖 {self.bot.user} としてログインしました！")
            print(f"📊 {len(self.bot.guilds)} 個のサーバーに参加しています")
            
            # ステータスを設定
            await self.bot.change_presence(
                activity=discord.Activity(
                    type=discord.ActivityType.watching,
                    name="自動通知システム"
                )
            )
        
        @self.bot.event
        async def on_guild_join(guild):
            """サーバーに参加した時の処理"""
            print(f"🎉 新しいサーバーに参加しました: {guild.name}")
            
            # 参加通知を送信
            embed = discord.Embed(
                title="🎉 ボットが参加しました！",
                description=f"サーバー: {guild.name}\nメンバー数: {guild.member_count}",
                color=0x00ff00,
                timestamp=datetime.now()
            )
            
            # システムチャンネルに通知を送信
            if guild.system_channel:
                try:
                    await guild.system_channel.send(embed=embed)
                except:
                    pass
    
    def setup_commands(self):
        """コマンドを設定"""
        
        @self.bot.command(name='ping')
        async def ping(ctx):
            """pingコマンド - ボットの応答時間を確認"""
            latency = round(self.bot.latency * 1000)
            embed = discord.Embed(
                title="🏓 Pong!",
                description=f"応答時間: {latency}ms",
                color=0x00ff00
            )
            await ctx.send(embed=embed)
        
        @self.bot.command(name='notify')
        async def notify(ctx, *, message=None):
            """notifyコマンド - 手動で通知を送信"""
            if not message:
                message = Config.DEFAULT_MESSAGE
            
            # webhookで通知を送信
            success = self.webhook_sender.send_message(
                f"📢 {message}\n👤 送信者: {ctx.author.display_name}"
            )
            
            if success:
                embed = discord.Embed(
                    title="✅ 通知を送信しました",
                    description=message,
                    color=0x00ff00
                )
            else:
                embed = discord.Embed(
                    title="❌ 通知の送信に失敗しました",
                    color=0xff0000
                )
            
            await ctx.send(embed=embed)
        
        @self.bot.command(name='status')
        async def status(ctx):
            """statusコマンド - ボットの状態を表示"""
            embed = discord.Embed(
                title="🤖 ボットの状態",
                color=0x0099ff
            )
            
            embed.add_field(
                name="🕐 起動時間",
                value=f"<t:{int(self.bot.start_time.timestamp())}:R>",
                inline=True
            )
            
            embed.add_field(
                name="📊 サーバー数",
                value=str(len(self.bot.guilds)),
                inline=True
            )
            
            embed.add_field(
                name="👥 総メンバー数",
                value=str(sum(g.member_count for g in self.bot.guilds)),
                inline=True
            )
            
            embed.add_field(
                name="🏓 応答時間",
                value=f"{round(self.bot.latency * 1000)}ms",
                inline=True
            )
            
            embed.add_field(
                name="🔄 通知間隔",
                value=f"{Config.NOTIFICATION_INTERVAL}秒",
                inline=True
            )
            
            await ctx.send(embed=embed)
        
        @self.bot.command(name='help')
        async def help_command(ctx):
            """helpコマンド - コマンド一覧を表示"""
            embed = discord.Embed(
                title="📚 コマンド一覧",
                description="利用可能なコマンドの一覧です",
                color=0x0099ff
            )
            
            commands_list = [
                ("!ping", "ボットの応答時間を確認"),
                ("!notify [メッセージ]", "手動で通知を送信"),
                ("!status", "ボットの状態を表示"),
                ("!help", "このヘルプを表示")
            ]
            
            for cmd, desc in commands_list:
                embed.add_field(name=cmd, value=desc, inline=False)
            
            await ctx.send(embed=embed)
    
    @tasks.loop(seconds=60)
    async def notification_task(self):
        """定期通知タスク"""
        try:
            # 設定された間隔で通知を送信
            if Config.NOTIFICATION_INTERVAL > 0:
                current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                message = f"{Config.DEFAULT_MESSAGE}\n⏰ {current_time}"
                
                self.webhook_sender.send_message(message)
                print(f"📢 定期通知を送信しました: {current_time}")
                
        except Exception as e:
            print(f"❌ 定期通知でエラーが発生しました: {e}")
    
    @notification_task.before_loop
    async def before_notification_task(self):
        """通知タスク開始前の処理"""
        await self.bot.wait_until_ready()
    
    async def start(self):
        """ボットを開始"""
        try:
            # 設定を検証
            Config.validate_config()
            
            print("🚀 Discordボットを起動しています...")
            await self.bot.start(Config.BOT_TOKEN)
            
        except Exception as e:
            print(f"❌ ボットの起動に失敗しました: {e}")

async def main():
    """メイン関数"""
    bot = DiscordBot()
    await bot.start()

if __name__ == "__main__":
    asyncio.run(main())
