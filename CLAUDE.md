# Claude自動化Tips & 生成AIニュース 毎朝配信

毎朝7時(日本時間)に、次の2つをLINEに投稿する。どちらも詳細ページ(GitHub Pages)へのリンクを付ける。

1. **Claude高度自動化Tips 5件**: Claudeを使った、事務作業の**高度な**自動化レシピ
2. **生成AI最新ニュース 5件**: 生成AIに関する最先端のニュース記事を日本語に訳し、解説したもの

- 公開URL: `https://cyneard2501-beep.github.io/claude-automation-tips/`
- LINE送信: `scripts/send_line.py`(Messaging API の broadcast。友だち全員に届く)

## 毎日の実行手順(定期実行ルーチンはこの順に必ず実行する)

1. **日付を決める**: `TZ=Asia/Tokyo date +%F` の結果を `DATE` とする(例: 2026-12-19)。
   `docs/tips/DATE/` と `docs/news/DATE/` が両方あれば、配信済みなので何もせず終了する。
2. **重複チェック**: `data/history.md`(Tips)と `data/news_history.md`(ニュース)を読み、過去と同じ内容は選ばない。

### A. 高度自動化Tips(5件)

3. **調査(WebSearch / WebFetch)**: 以下を満たすTipsを5つ選ぶ。
   - **高度であること(最重要)**。「コネクタでメールを要約」のような機能1つだけの基本的な使い方は対象外。
     次のような、複数の機能を組み合わせて業務フローごと自動化するレベルを目指す。
     - 複数のコネクタ・機能の連携(例: Gmail + Googleドライブ + カレンダーを横断して案件ごとの状況レポートを作る)
     - Skillsの自作(社内様式・判断基準・チェックリストを組み込んだ再利用できる処理)
     - Artifactsで小さな業務アプリを作る(入力フォーム、集計ダッシュボード、データ保存つきの管理表 など)
     - 定期実行(スケジュールタスク)や Claude in Chrome による、ブラウザ操作を含む作業の自動化
     - Claude Code(Web版・デスクトップ版)による、CSV/Excelの一括処理、ファイル整理、レポート自動生成
     - Projectsのナレッジ + 指示文の設計で、判断を伴う業務(審査、一次回答、チェック)を標準化
   - Claudeのアプリ(Web・デスクトップ・モバイル)と公式機能の範囲で実現できること。
     自前のサーバー構築や、有料APIキーの契約が必須のものは対象外。
   - 対象は事務作業(経理、総務、人事、営業事務、法務、問い合わせ対応、資料作成、データ管理 等)。5件で業務と機能を分散させる。
   - 根拠は Anthropic公式(docs.claude.com、support.claude.com、anthropic.com、claude.com のブログ等)を優先し、
     信頼できる解説記事で補う。SNSの噂や未確認情報は使わない。
   - 機能の提供状況(プランによる制限など)は必ず最新の公式情報で確認する。確認できなければ「未確認」と明記する。
4. **手順ページを作る**: Tipsごとに `templates/tip_template.md` の形式で `docs/tips/DATE/tip-1.md` 〜 `tip-5.md` を作成する。
   全体の構成図、設定手順、そのまま使えるプロンプトやSkillの記述例を必ず入れる。
5. **目次を作る**: `docs/tips/DATE/index.md` に5件のタイトル・難易度・要約と各ページへのリンクを書く。

### B. 生成AI最新ニュース(5件)

6. **調査(WebSearch / WebFetch)**: 直近48時間(なければ直近1週間)に公開された、生成AIに関するニュースを5件選ぶ。
   - 選定基準は「**技術的に最も進んでいる・業界へのインパクトが大きい**」もの。
     例: 新モデルの発表と性能、新しい研究成果(論文)、主要企業の大型発表、規制・政策の重要な動き。
     小さな製品アップデートや宣伝記事、まとめ記事は避ける。
   - 1社に偏らない(Anthropic、OpenAI、Google、Meta、Microsoft、xAI、中国勢、研究機関 などから分散させる)。
   - 情報源は一次情報(企業の公式ブログ・発表、論文、arXiv)か、信頼できる報道機関
     (Reuters、Bloomberg、The Verge、TechCrunch、Ars Technica、MIT Technology Review、日経 等)。SNSの噂は使わない。
   - 英語の記事を優先してよい。
7. **ニュースページを作る**: `templates/news_template.md` の形式で `docs/news/DATE/news-1.md` 〜 `news-5.md` を作成する。
   - 記事は**日本語で要約・翻訳**する(主要な事実・数値・発言の要点)。原文の全文を転載・逐語訳しない(著作権に配慮)。
   - 「何が新しいのか」「なぜ重要か」「事務・ビジネスへの影響」を日本語で解説する。
   - 原文記事へのリンクを必ず載せる。
8. **目次を作る**: `docs/news/DATE/index.md` に5件のタイトルと要約、各ページへのリンクを書く。

### C. 公開と送信

9. **トップページと履歴を更新**:
   - `docs/index.md` の「配信一覧」の先頭に `- DATE: [高度自動化Tips](tips/DATE/) / [生成AIニュース](news/DATE/)` を1行追加する。
   - `data/history.md` の末尾に `- DATE: Tipsタイトル1 / タイトル2 / ...` を追記する。
   - `data/news_history.md` の末尾に `- DATE: ニュースタイトル1(原文URL) / ...` を追記する。
10. **LINE本文を作る**: `outbox/DATE.txt` を以下の形式で作成する。`-----MESSAGE-----` の行で吹き出しが2つに分かれる。
    それぞれの吹き出しは1500文字程度まで。

    ```
    📌 Claude高度自動化Tips(M/D)

    ① タイトル【難易度: 中級/上級】
    要約を2〜3行で(何を組み合わせ、どの業務がどれくらい楽になるか)
    ▶ https://cyneard2501-beep.github.io/claude-automation-tips/tips/DATE/tip-1.html

    ② …(5件まで同じ形式)
    -----MESSAGE-----
    📰 生成AI最新ニュース(M/D)

    ① 日本語のタイトル(情報源名)
    要約と、なぜ重要かを2〜3行で
    ▶ https://cyneard2501-beep.github.io/claude-automation-tips/news/DATE/news-1.html

    ② …(5件まで同じ形式)

    一覧: https://cyneard2501-beep.github.io/claude-automation-tips/
    ```

11. **Gitに反映**: 変更をコミット(`Daily tips & news: DATE`)して `main` にpushする。
12. **公開を待つ**: GitHub Pagesの反映に1〜2分かかるため、
    `curl -s -o /dev/null -w '%{http_code}' <news-1のURL>` が 200 になるまで30秒間隔で最大10回確認する。
    10回待っても200にならない場合も、送信は行う(後から開けば読めるため)。
13. **LINEに送信**: `python3 scripts/send_line.py outbox/DATE.txt` を実行し、「送信成功」を確認する。
    環境変数 `LINE_CHANNEL_ACCESS_TOKEN` が未設定・送信失敗の場合は、その旨を正直に報告して終了する
    (ページ作成とpushは完了させておく)。トークンをファイルに書き出したり、コミットしたりしてはならない。

## ルール

- Tipsは「誰が・どの作業で・何分→何分になるか」がイメージできる具体性で書く。
- 誇張しない。Claudeの出力は人が確認する前提であることを手順ページに一言添える。
- ニュースは事実と解説(意見)を分けて書く。日付・数値は原文で確認したものだけを書く。
- 機密情報(トークン、個人情報)はリポジトリに含めない。このリポジトリは公開(Public)である。
