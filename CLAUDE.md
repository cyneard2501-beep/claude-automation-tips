# Claude自動化Tips 毎朝配信

毎朝7時(日本時間)に、**Web版Claude(claude.ai)で実装できる、実用的な事務作業の自動化Tips** を5つ集めて要約し、
LINEに投稿する。各Tipsには、自分で実践するための詳細手順ページ(GitHub Pages)へのリンクを付ける。

- 手順ページの公開URL: `https://cyneard2501-beep.github.io/claude-automation-tips/`
- LINE送信: `scripts/send_line.py`(Messaging API の broadcast。友だち全員に届く)

## 毎日の実行手順(定期実行ルーチンはこの順に必ず実行する)

1. **日付を決める**: `TZ=Asia/Tokyo date +%F` の結果を `DATE` とする(例: 2026-12-19)。
   `docs/tips/DATE/` が既にあれば、その日は配信済みなので何もせず終了する。
2. **重複チェック**: `data/history.md` を読み、過去に紹介したTipsと同じ内容は選ばない。
3. **調査(WebSearch / WebFetch)**: 以下を満たすTipsを5つ選ぶ。
   - claude.ai のWeb版(またはデスクトップ/モバイルアプリ)だけで実践できる。
     例: Projects、Artifacts、コネクタ(Gmail・Googleカレンダー・Googleドライブ等)、Skills、Research、
     ファイルアップロード、スタイル設定、Claude in Chrome など。
     プログラミングやAPIキー、サーバー構築が必要なものは対象外。
   - 対象は事務作業(メール、議事録、資料作成、表計算、データ整理、スケジュール調整、請求書・経費、問い合わせ対応 等)。
   - 5つのテーマはなるべく分散させる(同じ機能・同じ業務に偏らない)。
   - 根拠は Anthropic公式(docs.claude.com、support.claude.com、anthropic.com、claude.com のブログ等)を優先し、
     信頼できる解説記事で補う。SNSの噂や未確認情報は使わない。
   - 機能の提供状況(プランによる制限など)は必ず最新の公式情報で確認し、手順ページに書く。確認できなければ「未確認」と明記する。
4. **手順ページを作る**: Tipsごとに `templates/tip_template.md` の形式で
   `docs/tips/DATE/tip-1.md` 〜 `tip-5.md` を作成する。
   コピーしてそのまま使えるプロンプト例を必ず入れる。
5. **日別の目次を作る**: `docs/tips/DATE/index.md` に5件のタイトルと要約、各ページへのリンクを書く。
   さらに `docs/index.md` の「配信一覧」の先頭に `- [DATE](tips/DATE/)` を1行追加する。
6. **履歴を更新**: `data/history.md` の末尾に `- DATE: タイトル1 / タイトル2 / ...` を追記する。
7. **LINE本文を作る**: `outbox/DATE.txt` を以下の形式で作成する(全体で1500文字程度まで)。

   ```
   📌 Claude自動化Tips(M/D)

   ① タイトル
   要約を2〜3行で(何ができて、どれくらい楽になるか)
   ▶ https://cyneard2501-beep.github.io/claude-automation-tips/tips/DATE/tip-1.html

   ② …(5件まで同じ形式)

   一覧: https://cyneard2501-beep.github.io/claude-automation-tips/tips/DATE/
   ```

8. **Gitに反映**: 変更をコミット(`Daily tips: DATE`)して `main` にpushする。
9. **公開を待つ**: GitHub Pagesの反映に1〜2分かかるため、
   `curl -s -o /dev/null -w '%{http_code}' <tip-1のURL>` が 200 になるまで30秒間隔で最大10回確認する。
   10回待っても200にならない場合も、送信は行う(後から開けば読めるため)。
10. **LINEに送信**: `python3 scripts/send_line.py outbox/DATE.txt` を実行し、「送信成功」を確認する。
    環境変数 `LINE_CHANNEL_ACCESS_TOKEN` が未設定・送信失敗の場合は、その旨を正直に報告して終了する
    (ページ作成とpushは完了させておく)。トークンをファイルに書き出したり、コミットしたりしてはならない。

## ルール

- 1つのTipsは「誰が・どの作業で・何分→何分になるか」がイメージできる具体性で書く。
- 誇張しない。Claudeの出力は人が確認する前提であることを手順ページに一言添える。
- 機密情報(トークン、個人情報)はリポジトリに含めない。このリポジトリは公開(Public)である。
