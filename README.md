# Claude自動化Tips 毎朝配信

Web版Claude(claude.ai)で実践できる事務作業の自動化Tipsを毎朝7時(日本時間)に5つ調べ、
要約をLINEに投稿します。各Tipsの詳しい手順は GitHub Pages で公開します。

- 手順ページ: https://cyneard2501-beep.github.io/claude-automation-tips/
- 毎日の処理内容: [CLAUDE.md](CLAUDE.md)(Claude Codeの定期実行ルーチンがこの手順どおりに動きます)

## 仕組み

```
毎朝7時 Claude Codeの定期実行(クラウド)
  ├─ Webで調査してTipsを5つ選ぶ
  ├─ docs/tips/日付/ に手順ページを作成 → main にpush → GitHub Pagesで公開
  └─ scripts/send_line.py で LINE公式アカウントから一斉送信
```

## 初期設定

### 1. GitHub Pages を有効にする
リポジトリの Settings → Pages → Source を「Deploy from a branch」、Branch を `main` / `/docs` にして Save。

### 2. LINE公式アカウントを作り、Messaging API を有効にする
1. [LINE公式アカウントの作成ページ](https://entry.line.biz/start/jp/) からアカウントを作成(無料のコミュニケーションプランでOK)。
2. [LINE Official Account Manager](https://manager.line.biz/) で作ったアカウントを開き、
   設定 → Messaging API → 「Messaging APIを利用する」を押す(プロバイダーは新規作成でOK)。
3. [LINE Developers コンソール](https://developers.line.biz/console/) で同じチャネルを開き、
   「Messaging API設定」タブの一番下「チャネルアクセストークン(長期)」を発行する。
4. 同じタブのQRコードを自分のLINEで読み取り、友だち追加する。
5. (任意)Official Account Manager の応答設定で「応答メッセージ」をオフにしておくと、誤って話しかけたときの自動返信が出ません。

### 3. トークンを登録する(チャットやリポジトリには貼らない)
Claude Code の Environment 設定の Environment variables に以下を登録します。
```
LINE_CHANNEL_ACCESS_TOKEN=発行したトークン
```
ネットワークを制限している場合は、`api.line.me` と `cyneard2501-beep.github.io` への通信を許可してください。

### 4. 手動テスト
```
echo "テスト送信です" > /tmp/test.txt
python3 scripts/send_line.py /tmp/test.txt --dry-run   # 送らずに確認
python3 scripts/send_line.py /tmp/test.txt              # 実際に送信
```

## 費用の目安
LINE公式アカウントの無料プランは月200通まで。自分1人に毎日1通なら月31通程度で収まります。
友だちが増えると「通数 = 友だち数 × 送信回数」で数えられる点に注意してください。
