#!/usr/bin/env python3
"""
Discord Webhook 自動通知システム

Discord Bot トークンが不要で、webhookのみを使用して通知を送信します。
"""

import requests
import json
import time
import threading
from datetime import datetime
from config import Config

class DiscordNotificationSystem:
    """Discord webhookを使った通知システム"""
    
    def __init__(self, webhook_url=None):
        """
        通知システムの初期化
        
        Args:
            webhook_url (str): Discord webhook URL。Noneの場合は設定ファイルから取得
        """
        self.webhook_url = webhook_url or Config.WEBHOOK_URL
        if not self.webhook_url:
            raise ValueError("Webhook URLが設定されていません")
        
        self.is_running = False
        self.notification_thread = None
    
    def send_message(self, content, username=None, avatar_url=None, embeds=None):
        """
        メッセージを送信
        
        Args:
            content (str): 送信するメッセージ内容
            username (str, optional): webhookのユーザー名
            avatar_url (str, optional): webhookのアバターURL
            embeds (list, optional): 埋め込みメッセージのリスト
        
        Returns:
            bool: 送信成功時True、失敗時False
        """
        payload = {
            "content": content
        }
        
        if username:
            payload["username"] = username
        
        if avatar_url:
            payload["avatar_url"] = avatar_url
        
        if embeds:
            payload["embeds"] = embeds
        
        try:
            response = requests.post(
                self.webhook_url,
                json=payload,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 204:
                print(f"✅ メッセージを送信しました: {content[:50]}...")
                return True
            else:
                print(f"❌ メッセージ送信に失敗しました: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ メッセージ送信中にエラーが発生しました: {e}")
            return False
    
    def send_notification(self, title="通知", description="", color=0x00ff00):
        """
        通知メッセージを送信（埋め込み形式）
        
        Args:
            title (str): 通知のタイトル
            description (str): 通知の詳細
            color (int): 埋め込みの色（16進数）
        
        Returns:
            bool: 送信成功時True、失敗時False
        """
        embed = {
            "title": title,
            "description": description,
            "color": color,
            "timestamp": datetime.now().isoformat(),
            "footer": {
                "text": "Discord 自動通知システム"
            }
        }
        
        return self.send_message("", embeds=[embed])
    
    def start_automatic_notification(self, interval_seconds=None, message_template=None):
        """
        自動通知を開始
        
        Args:
            interval_seconds (int): 通知の間隔（秒）
            message_template (str): メッセージテンプレート
        """
        if interval_seconds is None:
            interval_seconds = Config.NOTIFICATION_INTERVAL
        
        if message_template is None:
            message_template = Config.DEFAULT_MESSAGE
        
        if self.is_running:
            print("⚠️ 自動通知は既に実行中です")
            return
        
        self.is_running = True
        self.notification_thread = threading.Thread(
            target=self._notification_loop,
            args=(interval_seconds, message_template),
            daemon=True
        )
        self.notification_thread.start()
        
        print(f"🔄 自動通知を開始しました（間隔: {interval_seconds}秒）")
        print("停止するには stop_automatic_notification() を呼び出してください")
    
    def _notification_loop(self, interval_seconds, message_template):
        """通知ループ（内部メソッド）"""
        while self.is_running:
            try:
                current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                message = f"{message_template}\n⏰ {current_time}"
                
                self.send_message(message)
                time.sleep(interval_seconds)
                
            except Exception as e:
                print(f"❌ 自動通知でエラーが発生しました: {e}")
                time.sleep(interval_seconds)
    
    def stop_automatic_notification(self):
        """自動通知を停止"""
        if not self.is_running:
            print("⚠️ 自動通知は実行されていません")
            return
        
        self.is_running = False
        if self.notification_thread:
            self.notification_thread.join(timeout=5)
        
        print("🛑 自動通知を停止しました")
    
    def send_test_message(self):
        """テストメッセージを送信"""
        print("🧪 テストメッセージを送信します...")
        
        # 通常のメッセージ
        success1 = self.send_message("🤖 Discord 自動通知システムのテストメッセージです！")
        
        # 埋め込みメッセージ
        success2 = self.send_notification(
            title="🎉 テスト通知",
            description="これは埋め込み形式のテスト通知です。\nシステムが正常に動作しています！",
            color=0x00ff00
        )
        
        if success1 and success2:
            print("✅ テストメッセージの送信に成功しました")
            return True
        else:
            print("❌ テストメッセージの送信に失敗しました")
            return False

def main():
    """メイン関数"""
    print("🚀 Discord Webhook 自動通知システムを開始します")
    print("=" * 50)
    
    try:
        # 設定を検証
        Config.validate_config()
        print("✅ 設定が正常に検証されました")
        
        # 通知システムを初期化
        notification_system = DiscordNotificationSystem()
        
        # テストメッセージを送信
        if notification_system.send_test_message():
            print("\n📝 自動通知を開始しますか？")
            print("1. 自動通知を開始")
            print("2. 終了")
            
            choice = input("選択してください (1 or 2): ").strip()
            
            if choice == "1":
                interval = input("通知間隔を秒で入力してください（デフォルト: 60）: ").strip()
                try:
                    interval = int(interval) if interval else 60
                except ValueError:
                    interval = 60
                
                notification_system.start_automatic_notification(interval)
                
                print("\n🔄 自動通知が開始されました")
                print("停止するには Enter キーを押してください")
                input()
                
                notification_system.stop_automatic_notification()
            else:
                print("👋 終了します")
        
    except Exception as e:
        print(f"❌ エラーが発生しました: {e}")
        print("📝 .envファイルでDISCORD_WEBHOOK_URLが設定されているか確認してください")

if __name__ == "__main__":
    main()
