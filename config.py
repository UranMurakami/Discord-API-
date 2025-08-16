import os
from dotenv import load_dotenv

# .envファイルから環境変数を読み込み
load_dotenv()

class Config:
    """Discord webhook通知の設定クラス"""
    
    # Webhook URL（.envファイルから取得）
    WEBHOOK_URL = os.getenv('DISCORD_WEBHOOK_URL')
    
    # 通知の間隔（秒）
    NOTIFICATION_INTERVAL = int(os.getenv('NOTIFICATION_INTERVAL', 60))
    
    # 通知メッセージのテンプレート
    DEFAULT_MESSAGE = "🔔 自動通知です！"
    
    @classmethod
    def validate_config(cls):
        """設定が正しく設定されているかチェック"""
        if not cls.WEBHOOK_URL:
            raise ValueError("DISCORD_WEBHOOK_URLが設定されていません。.envファイルを確認してください。")
        
        return True
