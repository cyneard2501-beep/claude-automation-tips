# Claude自動化Tips 毎朝配信

Claudeで実践できる高度な事務作業の自動化Tipsと、生成AIの最新ニュースを毎朝7時(日本時間)に5件ずつ調べ、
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

### 2. LINE公式アカウントを作り、トークンを発行する
LINEの画面は変わることがあるため、ボタン名が少し違う場合は近いものを選んでください。

**A. LINE公式アカウントを作る**
1. [ビジネスIDの登録ページ](https://account.line.biz/signup?redirectUri=https://entry.line.biz/form/entry/unverified) を開き、「LINEアカウントで登録」を選ぶ。
2. 表示されたフォームに、アカウント名(例: Claude自動化Tips)や業種などを入力して作成する。業種は「個人」系の近いものでOK。

**B. Messaging APIを有効にする**
1. [LINE Official Account Manager](https://manager.line.biz/) を開き、作ったアカウントを選ぶ。
2. 右上の「設定」→ 左メニューの「Messaging API」→「Messaging APIを利用する」を押す。
3. 開発者情報(名前・メール)を聞かれたら入力。プロバイダーは「新規作成」で任意の名前(例: 自分の名前)を付ける。後から変更できないので注意。
4. プライバシーポリシー等のURLは空欄のままでOK。

**C. トークンを発行する**
1. [LINE Developers コンソール](https://developers.line.biz/console/) を開き、Bで作ったプロバイダー → アカウント名のチャネルを開く。
2. 「Messaging API設定」タブを開き、一番下までスクロール。
3. 「チャネルアクセストークン(長期)」の「発行」を押す。表示された長い文字列がトークン。

**D. 友だち追加する**
同じ「Messaging API設定」タブの上の方にあるQRコードを、スマホのLINEで読み取って友だち追加する。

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
