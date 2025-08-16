#!/usr/bin/env python3
"""
Discord 自動通知ボットの使用例

このファイルは、webhook送信機能の基本的な使用方法を示しています。
実際に使用する前に、.envファイルで適切な設定を行ってください。
"""

from webhook_sender import DiscordWebhookSender
from config import Config
import time

def example_basic_usage():
    """基本的な使用例"""
    print("=== 基本的な使用例 ===")
    
    try:
        # webhook送信クラスを初期化
        sender = DiscordWebhookSender()
        
        # 簡単なメッセージを送信
        print("1. 簡単なメッセージを送信...")
        sender.send_message("👋 こんにちは！Discord Bot です。")
        
        # 埋め込みメッセージを送信
        print("2. 埋め込みメッセージを送信...")
        sender.send_notification(
            title="🎉 テスト通知",
            description="これは埋め込み形式の通知メッセージです。",
            color=0x00ff00  # 緑色
        )
        
        print("✅ 基本的な使用例が完了しました！")
        
    except Exception as e:
        print(f"❌ エラーが発生しました: {e}")

def example_custom_messages():
    """カスタムメッセージの例"""
    print("\n=== カスタムメッセージの例 ===")
    
    try:
        sender = DiscordWebhookSender()
        
        # カスタムユーザー名でメッセージを送信
        print("1. カスタムユーザー名でメッセージを送信...")
        sender.send_message(
            content="🔔 システム通知です",
            username="システムボット",
            avatar_url="https://example.com/avatar.png"
        )
        
        # 異なる色の埋め込みメッセージ
        print("2. 警告メッセージを送信...")
        sender.send_notification(
            title="⚠️ 警告",
            description="これは警告メッセージです。",
            color=0xffaa00  # オレンジ色
        )
        
        print("3. エラーメッセージを送信...")
        sender.send_notification(
            title="❌ エラー",
            description="これはエラーメッセージです。",
            color=0xff0000  # 赤色
        )
        
        print("✅ カスタムメッセージの例が完了しました！")
        
    except Exception as e:
        print(f"❌ エラーが発生しました: {e}")

def example_scheduled_notification():
    """定期通知の例（短時間）"""
    print("\n=== 定期通知の例（10秒間隔で3回） ===")
    
    try:
        sender = DiscordWebhookSender()
        
        print("10秒間隔で3回通知を送信します...")
        print("停止するには Ctrl+C を押してください")
        
        count = 0
        while count < 3:
            current_time = time.strftime("%H:%M:%S")
            message = f"🕐 定期通知 #{count + 1}\n⏰ {current_time}"
            
            sender.send_message(message)
            count += 1
            
            if count < 3:
                print(f"✅ 通知 #{count} を送信しました。10秒待機...")
                time.sleep(10)
        
        print("✅ 定期通知の例が完了しました！")
        
    except Exception as e:
        print(f"❌ エラーが発生しました: {e}")

def main():
    """メイン関数"""
    print("🚀 Discord 自動通知ボットの使用例を開始します")
    print("=" * 50)
    
    # 設定を検証
    try:
        Config.validate_config()
        print("✅ 設定が正常に検証されました")
    except Exception as e:
        print(f"❌ 設定エラー: {e}")
        print("📝 .envファイルを確認してください")
        return
    
    # 使用例を実行
    example_basic_usage()
    example_custom_messages()
    example_scheduled_notification()
    
    print("\n" + "=" * 50)
    print("🎉 すべての使用例が完了しました！")
    print("\n📚 詳細な使用方法は README.md を参照してください")

if __name__ == "__main__":
    main()
