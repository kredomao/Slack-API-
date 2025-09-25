#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Slack API メッセージ投稿サンプル (Python版)
使用方法: python python_slack_example.py [チャンネルID] [メッセージ]
"""

import os
import sys
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

# 認証情報（環境変数から取得）
SLACK_BOT_TOKEN = os.environ.get("SLACK_BOT_TOKEN")

if not SLACK_BOT_TOKEN:
    print("❌ エラー: SLACK_BOT_TOKEN環境変数が設定されていません")
    print("以下のコマンドで設定してください:")
    print("export SLACK_BOT_TOKEN='your_token_here'")
    print("または .envファイルを作成してください")
    sys.exit(1)

def get_channel_list():
    """チャンネル一覧を取得してチャンネルIDを確認"""
    client = WebClient(token=SLACK_BOT_TOKEN)
    try:
        response = client.conversations_list(types="public_channel,private_channel")
        print("利用可能なチャンネル:")
        print("-" * 50)
        for channel in response["channels"]:
            print(f"名前: #{channel['name']}")
            print(f"ID: {channel['id']}")
            print(f"タイプ: {'プライベート' if channel['is_private'] else 'パブリック'}")
            print("-" * 50)
        return response["channels"]
    except SlackApiError as e:
        print(f"チャンネル一覧取得エラー: {e.response['error']}")
        return []

def post_message(channel_id, text, blocks=None):
    """指定されたチャンネルにメッセージを投稿"""
    client = WebClient(token=SLACK_BOT_TOKEN)
    
    try:
        # メッセージ投稿
        response = client.chat_postMessage(
            channel=channel_id,
            text=text,
            blocks=blocks
        )
        
        print("✅ メッセージ投稿成功!")
        print(f"チャンネル: {response['channel']}")
        print(f"タイムスタンプ: {response['ts']}")
        print(f"メッセージ: {text}")
        return response
        
    except SlackApiError as e:
        print(f"❌ エラーが発生しました: {e.response['error']}")
        
        # よくあるエラーの対処法を表示
        error_code = e.response['error']
        if error_code == 'missing_scope':
            print("💡 解決方法: Slack アプリに 'chat:write' スコープを追加してください")
        elif error_code == 'not_in_channel':
            print("💡 解決方法: ボットを該当チャンネルに招待してください")
        elif error_code == 'channel_not_found':
            print("💡 解決方法: チャンネルIDが正しいか確認してください")
        elif error_code == 'not_authed':
            print("💡 解決方法: ボットトークンが正しいか確認してください")
            
        raise

def post_rich_message(channel_id):
    """Block Kitを使ったリッチメッセージの例"""
    blocks = [
        {
            "type": "header",
            "text": {
                "type": "plain_text",
                "text": "🤖 Slack API テスト"
            }
        },
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": "*こんにちは！* これはPythonから送信されたテストメッセージです。\n\n:white_check_mark: Slack API接続成功\n:robot_face: ボット動作正常"
            }
        },
        {
            "type": "divider"
        },
        {
            "type": "context",
            "elements": [
                {
                    "type": "mrkdwn",
                    "text": f"送信日時: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
                }
            ]
        }
    ]
    
    return post_message(channel_id, "Slack API テストメッセージ", blocks)

def main():
    """メイン処理"""
    if len(sys.argv) == 1:
        print("🔍 利用可能なチャンネルを確認中...")
        get_channel_list()
        print("\n使用方法:")
        print("  python python_slack_example.py [チャンネルID] [メッセージ]")
        print("  python python_slack_example.py [チャンネルID] rich  # リッチメッセージ")
        return
    
    if len(sys.argv) < 3:
        print("使用方法: python python_slack_example.py [チャンネルID] [メッセージ]")
        return
    
    channel_id = sys.argv[1]
    message_type = sys.argv[2]
    
    if message_type == "rich":
        post_rich_message(channel_id)
    else:
        message = " ".join(sys.argv[2:])
        post_message(channel_id, message)

if __name__ == "__main__":
    main()
