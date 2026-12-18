#!/usr/bin/env python3
"""LINE公式アカウント(Messaging API)から、友だち全員にテキストを一斉送信する。

使い方:
    python3 scripts/send_line.py outbox/2026-12-19.txt
    python3 scripts/send_line.py outbox/2026-12-19.txt --dry-run   # 送信せず内容と文字数だけ表示

必要な環境変数:
    LINE_CHANNEL_ACCESS_TOKEN  Messaging APIチャネルの「チャネルアクセストークン(長期)」

メッセージファイル中の「-----MESSAGE-----」だけの行で区切ると、別々の吹き出しとして送る(最大5つ)。
送信先はブロードキャスト(友だち追加している全員)。自分だけが友だちなら自分にだけ届く。
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request

BROADCAST_URL = "https://api.line.me/v2/bot/message/broadcast"
MAX_TEXT_LEN = 5000  # LINEのテキストメッセージ1通あたりの上限
MAX_MESSAGES = 5     # 1リクエストで送れるメッセージ数の上限
SEPARATOR = "-----MESSAGE-----"  # この行で区切ると、別々の吹き出しとして送る


def split_text(text: str) -> list[str]:
    """5000文字を超える場合、段落単位で複数メッセージに分割する。"""
    if len(text) <= MAX_TEXT_LEN:
        return [text]
    chunks, current = [], ""
    for para in text.split("\n\n"):
        candidate = f"{current}\n\n{para}" if current else para
        if len(candidate) <= MAX_TEXT_LEN:
            current = candidate
        else:
            if current:
                chunks.append(current)
            current = para[:MAX_TEXT_LEN]
    if current:
        chunks.append(current)
    return chunks


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("message_file")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    with open(args.message_file, encoding="utf-8") as f:
        text = f.read().strip()
    if not text:
        print("エラー: メッセージが空です。", file=sys.stderr)
        return 1

    chunks = []
    for part in text.split(SEPARATOR):
        if part.strip():
            chunks.extend(split_text(part.strip()))
    if len(chunks) > MAX_MESSAGES:
        print(f"警告: 吹き出しが{len(chunks)}個あり、先頭{MAX_MESSAGES}個だけ送ります。", file=sys.stderr)
        chunks = chunks[:MAX_MESSAGES]
    if args.dry_run:
        for i, c in enumerate(chunks, 1):
            print(f"--- message {i} ({len(c)}文字) ---\n{c}\n")
        return 0

    token = os.environ.get("LINE_CHANNEL_ACCESS_TOKEN", "").strip()
    if not token:
        print("エラー: 環境変数 LINE_CHANNEL_ACCESS_TOKEN が未設定です。", file=sys.stderr)
        return 1

    body = json.dumps(
        {"messages": [{"type": "text", "text": c} for c in chunks]},
        ensure_ascii=False,
    ).encode("utf-8")
    req = urllib.request.Request(
        BROADCAST_URL,
        data=body,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as res:
            print(f"送信成功: HTTP {res.status} / {len(chunks)}通")
            return 0
    except urllib.error.HTTPError as e:
        print(f"送信失敗: HTTP {e.code} {e.read().decode('utf-8', 'replace')}", file=sys.stderr)
        return 1
    except urllib.error.URLError as e:
        print(f"送信失敗(接続エラー): {e.reason}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
