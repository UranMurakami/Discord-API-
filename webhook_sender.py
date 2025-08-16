import requests
import json
import time
from datetime import datetime
from config import Config

class DiscordWebhookSender:
    """Discord webhookを使ってメッセージを送信するクラス"""
    
    def __init__(self, webhook_url=None):
        """
        webhook送信クラスの初期化
        
        Args:
            webhook_url (str): Discord webhook URL。Noneの場合は設定ファイルから取得
        """
        self.webhook_url = webhook_url or Config.WEBHOOK_URL
        if not self.webhook_url:
            raise ValueError("Webhook URLが設定されていません")
    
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
                "text": "Discord Bot 自動通知"
            }
        }
        
        return self.send_message("", embeds=[embed])
    
    def send_scheduled_notification(self, interval_seconds=60, message_template=None):
        """
        定期的に通知を送信
        
        Args:
            interval_seconds (int): 通知の間隔（秒）
            message_template (str): メッセージテンプレート
        """
        if message_template is None:
            message_template = Config.DEFAULT_MESSAGE
        
        print(f"🔄 {interval_seconds}秒間隔で通知を開始します...")
        print("停止するには Ctrl+C を押してください")
        
        try:
            while True:
                current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                message = f"{message_template}\n⏰ {current_time}"
                
                self.send_message(message)
                time.sleep(interval_seconds)
                
        except KeyboardInterrupt:
            print("\n🛑 通知を停止しました")
        except Exception as e:
            print(f"❌ 通知中にエラーが発生しました: {e}")

def main():
    """テスト用のメイン関数"""
    try:
        # 設定を検証
        Config.validate_config()
        
        # webhook送信クラスを初期化
        sender = DiscordWebhookSender()
        
        # テストメッセージを送信
        print("🧪 テストメッセージを送信します...")
        success = sender.send_message("🤖 Discord Bot のテストメッセージです！")
        
        if success:
            print("✅ テストメッセージの送信に成功しました")
        else:
            print("❌ テストメッセージの送信に失敗しました")
            
    except Exception as e:
        print(f"❌ エラーが発生しました: {e}")

if __name__ == "__main__":
    main()
