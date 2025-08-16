# Discord Webhook 自動通知システム

Discord webhookを使用して、特定のチャンネルに自動通知を送信するPythonシステムです。Discord Bot トークンは不要で、webhookのみで動作します。

## 🚀 機能

- **自動定期通知**: 設定した間隔で自動的にメッセージを送信
- **webhook送信**: Discord webhookを使用した安全なメッセージ送信
- **埋め込みメッセージ**: 美しい埋め込み形式での通知
- **シンプル設定**: webhook URLのみで動作

## 📋 必要なもの

- Python 3.8以上
- Discordアカウント
- Discordサーバー（管理者権限）

## 🛠️ セットアップ

### 1. 依存関係のインストール

```bash
pip install -r requirements.txt
```

### 2. Webhook の作成

1. 通知を送信したいチャンネルで右クリック
2. 「編集」→「インテグレーション」→「Webhook」
3. 「新しいWebhook」をクリック
4. Webhook名を入力して作成
5. 「Webhook URL」をコピー

### 3. 環境変数の設定

`env_example.txt` を参考に、`.env` ファイルを作成：

```env
DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/your_webhook_url_here
NOTIFICATION_INTERVAL=60
```

**⚠️ 重要**: `.env`ファイルは機密情報を含むため、GitHubにアップロードされません。
実際のwebhook URLは、ローカル環境でのみ設定してください。

## 🎮 使用方法

### シンプルな通知システムの起動

```bash
python simple_notification.py
```

### Webhook送信のテスト

```bash
python webhook_sender.py
```

## 📁 ファイル構成

```
discord/
├── requirements.txt          # 依存関係（シンプル版）
├── config.py                # 設定管理
├── simple_notification.py   # メインの通知システム
├── webhook_sender.py        # webhook送信機能
├── env_example.txt          # 環境変数の例
└── README.md               # このファイル
```

## ⚙️ 設定項目

| 項目 | 説明 | デフォルト値 |
|------|------|-------------|
| `DISCORD_WEBHOOK_URL` | webhookのURL | 必須 |
| `NOTIFICATION_INTERVAL` | 通知間隔（秒） | 60 |

## 🔧 カスタマイズ

### 通知メッセージの変更

`config.py` の `DEFAULT_MESSAGE` を変更：

```python
DEFAULT_MESSAGE = "🔔 カスタム通知メッセージです！"
```

### 通知間隔の変更

`.env` ファイルで `NOTIFICATION_INTERVAL` を変更：

```env
NOTIFICATION_INTERVAL=300  # 5分間隔
```

### 埋め込みメッセージの色を変更

`simple_notification.py` の `send_notification` メソッドで色を指定：

```python
notification_system.send_notification(
    title="通知",
    description="メッセージ内容",
    color=0xff0000  # 赤色
)
```

## 🚨 注意事項

- webhook URLは機密情報なので適切に管理してください
- 通知間隔は短すぎるとDiscordのレート制限に引っかかる可能性があります
- webhookは削除されると使用できなくなります

## 🔒 セキュリティ

### GitHubリポジトリでの機密情報保護
- `.env`ファイルは`.gitignore`に含まれており、GitHubにアップロードされません
- webhook URLやトークンなどの機密情報は、ローカル環境でのみ設定してください
- 機密情報を含むファイルは絶対にコミットしないでください

### 推奨されるセキュリティ対策
1. **環境変数の使用**: 本番環境では環境変数を使用
2. **webhook URLの管理**: 定期的にwebhook URLを更新
3. **アクセス制限**: 必要最小限の権限のみを付与
4. **ログの確認**: 異常なアクセスがないか定期的に確認

## 🐛 トラブルシューティング

### 通知が送信されない
- webhook URLが正しく設定されているか確認
- チャンネルにwebhookの権限があるか確認
- webhookが削除されていないか確認

### エラーメッセージが表示される
- ログを確認して具体的なエラー内容を確認
- 設定ファイルの構文エラーがないか確認

## 💡 初心者向けの説明

### webhookとは？
- webhookは、外部サービスからDiscordチャンネルにメッセージを送信する仕組みです
- ボットをサーバーに招待する必要がありません
- 設定が簡単で、セキュリティも高いです

### 従来のボットとの違い
- **従来**: Discord Bot トークンが必要、サーバーに招待が必要
- **webhook**: webhook URLのみ、招待不要、シンプル

## 📞 サポート

問題が発生した場合は、以下を確認してください：

1. ログメッセージの内容
2. 設定ファイルの内容
3. webhookの設定
4. チャンネルの権限設定

## 📄 ライセンス

このプロジェクトはMITライセンスの下で公開されています。
