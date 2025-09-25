# 🤖 Slack API メッセージ投稿サンプル (Python)

Slack APIを使ってメッセージを投稿するPythonサンプルコードです。シンプルなテキストメッセージから、Block Kitを使ったリッチなメッセージまで対応しています。

## 📋 目次

- [認証情報](#認証情報)
- [セットアップ](#セットアップ)
- [使用方法](#使用方法)
- [よくあるエラーと対処法](#よくあるエラーと対処法)
- [セキュリティについて](#セキュリティについて)

## 🔑 認証情報

**⚠️ 重要: セキュリティについて**

認証情報（トークンやシークレット）は**絶対にGitHubに公開してはいけません**。
このリポジトリでは環境変数を使用してセキュアに管理します。

必要な認証情報：
- **Slack Bot Token** (xoxb- で始まる)
- Client ID
- Client Secret  
- Signing Secret
- App ID

## 🚀 セットアップ

### ⚠️ 重要: 環境変数の設定

**GitHubからクローンした場合、まず最初に環境変数を設定してください:**

#### 方法1: 環境変数で設定（推奨）
```bash
export SLACK_BOT_TOKEN="your_bot_token_here"
```

#### 方法2: .envファイルを作成
```bash
# .env.exampleをコピーして.envファイルを作成
cp .env.example .env

# .envファイルを編集してあなたのトークンを設定
SLACK_BOT_TOKEN=your_bot_token_here
```

### Python環境のセットアップ

```bash
# 依存関係をインストール
pip install -r requirements.txt

# または個別にインストール
pip install slack-sdk==3.29.0
```

## 💻 使用方法

```bash
# チャンネル一覧を表示
python python_slack_example.py

# シンプルなメッセージを投稿
python python_slack_example.py C01234567 "こんにちは、Pythonから投稿です！"

# リッチメッセージ（Block Kit）を投稿
python python_slack_example.py C01234567 rich
```

## 🔍 チャンネルIDの確認方法

### 方法1: サンプルコードを使用
どのサンプルコードも、引数なしで実行するとチャンネル一覧が表示されます。

### 方法2: Slack UIから確認
1. Slackでチャンネルを開く
2. URLを確認する（例: `https://app.slack.com/client/T.../C01234567`）
3. `C...` の部分がチャンネルIDです

### 方法3: コードで確認
```python
# python_slack_example.pyを引数なしで実行
python python_slack_example.py
```

## 🚨 よくあるエラーと対処法

### `missing_scope` エラー
**原因**: Slackアプリに必要なスコープが設定されていない

**解決方法**:
1. [Slack API Apps](https://api.slack.com/apps) にアクセス
2. 該当アプリを選択
3. 「OAuth & Permissions」→「Bot Token Scopes」
4. 最低でも `chat:write` を追加
5. 「Reinstall to Workspace」でアプリを再インストール

### `not_in_channel` エラー
**原因**: ボットがチャンネルのメンバーではない（特にプライベートチャンネル）

**解決方法**:
1. Slackでチャンネルを開く
2. 「@[ボット名]」でボットを招待
3. または `chat:write.public` スコープを追加（パブリックチャンネルの場合）

### `channel_not_found` エラー
**原因**: チャンネルIDが間違っている

**解決方法**:
- サンプルコードでチャンネル一覧を確認
- SlackのURLから正しいチャンネルIDを取得

### `not_authed` エラー
**原因**: ボットトークンが無効または期限切れ

**解決方法**:
- Slack APIアプリの設定を確認
- 新しいトークンを取得して更新

## 🔒 セキュリティについて

### ⚠️ 重要な注意事項

1. **トークンの管理**: 実際の運用では認証情報を環境変数で管理してください
   ```bash
   export SLACK_BOT_TOKEN="xoxe.xoxp-..."
   ```

2. **ソースコード管理**: トークンをGitにコミットしないでください
   ```bash
   # .gitignore に追加
   .env
   *.secret
   ```

3. **最小権限の原則**: 必要最小限のスコープのみを付与してください
   - メッセージ投稿のみ: `chat:write`
   - パブリックチャンネルへの投稿: `chat:write.public`
   - チャンネル一覧取得: `channels:read`

4. **ローテーション**: 定期的にトークンを更新してください

## 📚 参考資料

- [Slack API Documentation](https://api.slack.com/)
- [chat.postMessage API](https://api.slack.com/methods/chat.postMessage)
- [Block Kit Builder](https://app.slack.com/block-kit-builder)
- [OAuth Scopes](https://api.slack.com/scopes)

## 🤝 サポート

質問や問題がある場合は、以下を確認してください：

1. エラーメッセージと対処法の確認
2. Slackアプリの設定確認
3. チャンネルへのボット招待確認
4. トークンの有効性確認

---

Happy Slack API coding! 🎉
