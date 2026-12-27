# 037_net_search — ネット収集リサーチ

**作成日**: 260416 ／ **改称**: 260705（`037_other` → `037_net_search`）

---

## このフォルダについて

ネット上の **YouTube / 記事 / ポッドキャスト** を収集し、
**要約・全文（整文）・周辺知識のQ&A** に落とし込むフォルダ。

- 各コンテンツ = 1ページ（HTML）
- 一覧は [index.html](index.html)（メインページ）。各ページを行にしたテーブルで管理
- フォルダごと `.gitignore`（非公開・ローカル閲覧のみ）

### メインページ（index.html）のカラム

| カラム | 内容 |
|--------|------|
| 題名 | コンテンツのタイトル（各ページへリンク） |
| 公開日 | コンテンツが出た日（YouTube投稿日 / 記事post日） |
| ジャンル | 地政学・エネルギー・AI 等、複数ラベル（チップで絞り込み可） |
| 依頼日 | Kyoが作成を依頼した日（＝ページ作成日） |
| サマリ | 超簡単な内容サマリ |
| 元URL | 元投稿のURL |

### 各コンテンツページの中身（目安）

- TL;DR / キーポイント / 見出し付き詳細サマリ
- 整文スクリプト（情報量を保ったまま読める全文）
- 周辺知識・用語のQ&A・解説
- ※Dwarkesh系は英語原文＋日英対訳の5セクション構成（下記）

---

## YouTube URL を渡されたときの標準セット（2026-10-05〜毎回）

手本：[261005_a16z_ai_electricians.html](261005_a16z_ai_electricians.html)

### 0. 取得
- `yt-dlp` でメタ情報（タイトル・チャンネル・公開日・長さ）、説明欄（チャプター）、字幕（英語は `en-orig`）を取る。字幕取得が429で失敗したら言語を絞って再試行する。

### 1. ページはタブ3枚
- **Digest**：要約と深掘り（左にscroll-spyの目次）
- **日本語要約**：全文の和訳を、対話形式ではなくチャプターごとの地の文に書き直したもの。情報はほぼ落とさない（相づち・繰り返しだけ削る。分量は和訳の7〜9割が目安）
- **Script（全文・英日対訳）**：全文を英語と和訳で交互に並べる

### 2. Digest タブの必須セクション
1. **3行まとめ**
2. **登場人物**：一人ずつ、生い立ち・学歴・職歴・起業や売却・人物像・**動画での役回り**を書く。名前だけ出てくる人は表にまとめる。人物同士の関係（元同僚など）も書く
3. **予備知識**：番組・組織の説明、前提になる歴史や業界の常識、用語、**たとえ話の元ネタ**、視聴ガイド（チャプターごとの中身）
4. **依頼テーマの深掘り**：Kyoが指定した論点だけ（指定外の論点は勝手に増やさない）
5. **動画での該当発言**：英語原文＋和訳、時刻と話者
6. **論点 / Q&A / 出典と留意点**（話者の発言を裏取りできたかどうか、数字の誤りがあれば指摘）

### 3. Script タブのルール
- **全文**を載せる（要約しない）。自動字幕の誤認識（固有名詞など）を直し、言いよどみは削る
- 1段落＝1話者の1まとまり（目安40〜120語）。段落ごとに時刻と話者（推定なら注記）を付け、チャプター見出しで区切る
- 英語 → 和訳 の順に交互に並べる
- **単語解説**：少し難しい語・句・イディオムに印を付け、段落の直後に折りたたみで置く。項目は「意味・語源・よく使うチャンク・ニュアンス・類義語・対義語・動画での使われ方」。全体で60〜100語が目安
- 長い動画は時間帯で分けてサブエージェントに並行で訳させ、最後に結合する（重複する単語解説は最初の1つだけ残す）

### 4. 仕上げ
- ヘッダーのmeta欄に **`Last updated: YYYYMMDDHHMM`**（JST、例 `202610052253`）を書く。追記・修正のたびに必ず更新する
- `respcheck.js` でレスポンシブを実測 → index.html と README に行を追加 → `gen_private_index.py` → commit/push → **Pagesのビルド完了とURLが200を返すことを確認してから報告**

---

## Dwarkesh Podcast とは

**Dwarkesh Patel**（ドワルケシュ・パテル）によるロングフォームインタビューポッドキャスト。
AI研究者・起業家・投資家・経済学者など、世界最前線の知識人を深く掘り下げる。
トランスクリプトは [dwarkesh.com](https://www.dwarkesh.com) で全文公開。

Dwarkesh系ファイルは5セクション構成：原文（verbatim）／英語（整形版）／日本語訳（全文）／日本語（要点）／知識・単語解説。

---

## コンテンツ一覧

| ファイル | 種別 | 題名 | 公開日 | 依頼日 |
|--------|------|------|--------|--------|
| [261227_tvasahi_powerx_ito_battery.html](261227_tvasahi_powerx_ito_battery.html) | YouTube | 電力におけるパラダイムシフト — 「5円で貯めて13〜14円」・国産蓄電池・17歳起業→ZOZO→PowerX（テレ朝 Podcast ENERGY LEADERS #7 × 伊藤正裕／PowerX、MC 山口豊） | 2026-12-17 | 2026-12-27 |
| [261218_xtv_yc_fall2026_fukuyama.html](261218_xtv_yc_fall2026_fukuyama.html) | YouTube | YC 2026秋バッチ総ざらい — 新しい合格ライン「3億→30億→150億」と注目の投資先5社（スタートアップ オフレコ対談 × 福山太郎／Rice Capital） | 2026-12-17 | 2026-12-18 |
| [261211_ilb_flapping_airplanes_gpu_waste.html](261211_ilb_flapping_airplanes_gpu_waste.html) | Podcast | なぜ全GPUは思ったより無駄にしているのか — データ効率1万倍の賭けとメガカーネル（Invest Like the Best × Flapping Airplanes／Ben & Asher Spector） | 2026-12-10 | 2026-12-11 |
| [261021_deepmind_gemini4_argon_cornhole.html](261021_deepmind_gemini4_argon_cornhole.html) | YouTube | Gemini 4 Argon、動画を見てヒューマノイドに豆袋投げを覚えさせる — robotics市場の今・狙い・難しさ（Google DeepMind × Apptronik Apollo 2） | 2026-10-13 | 2026-10-21 |
| [261016_pivot_tamura_370tn_power.html](261016_pivot_tamura_370tn_power.html) | YouTube | 高市370兆円投資の罠 — AIより電力にもっと張れ（AIの正体は8割ハードウェア・電力は分母・撤退基準）（PIVOT × 田村耕太郎） | 2026-10-12 | 2026-10-16 |
| [261015_blackstone_masayoshi_son.html](261015_blackstone_masayoshi_son.html) | YouTube | 孫正義、ブラックストーンに登場 — 「これまでの全部はウォームアップ」・超知能・ロボット・70%の法則（Inside Blackstone × Christine Anderson／Debrief Steve Schwarzman） | 2026-10-13 | 2026-10-15 |
| [261013_cheeky_pint_muse_wonder.html](261013_cheeky_pint_muse_wonder.html) | YouTube | Muse Wonder：ザッカーバーグ×ワンの「1,000億ドルのAI」— Meta初のフロンティアモデルとMSLの作り方（Cheeky Pint × John Collison） | 2026-10-12 | 2026-10-13 |
| [261005_a16z_ai_electricians.html](261005_a16z_ai_electricians.html) | YouTube | AIが「電気工事士」を大量に生む — 電気技師とは何か・なぜ重要か・日米の違い（a16z Machine Age Fund回） | 2026-08-28 | 2026-10-05 |
| [261003_mhi_shimonoseki_shipbuilding.html](261003_mhi_shimonoseki_shipbuilding.html) | 記事 | 三菱重工、1千億円投じ下関の造船能力増強 — 長州出島に船体ブロック工場・国が最大400億円（共同通信） | 2026-10-02 | 2026-10-03 |
| [260924_ilb_moritz_outsider.html](260924_ilb_moritz_outsider.html) | Podcast | Michael Moritz — 40年の投資と執筆／「よそ者（Ausländer）」という原体験（Invest Like the Best EP.491「The Outsider」） | 2026-09-16 | 2026-09-24 |
| [260918_pivot_caddi_physical_limits.html](260918_pivot_caddi_physical_limits.html) | YouTube | AI時代にこそ、日本の製造業は強い — 物的限界・118工程の並列化・暗黙知というIP（PIVOT × キャディ加藤勇志郎） | 2026-09-17 | 2026-09-18 |
| [260904_pg_yc_ambition_formidable.html](260904_pg_yc_ambition_formidable.html) | YouTube | Paul Graham On Startups, Ambition, and Great Founders — 野心・formidable・「AGIは線ではなくにじみ」（Y Combinator × PG／聞き手 Vivian Shen） | 2026-09-03 | 2026-09-04 |
| [260831_yobinori_semiconductor.html](260831_yobinori_semiconductor.html) | YouTube | 1時間以上かけてしっかりと学ぶ半導体 — ダイオード/トランジスタ/MOSFET/CMOS/製造工程（ヨビノリ × SCREENホールディングス） | 2026-08-29 | 2026-08-31 |
| [260824_dempsey_dear_vcs_just_give_up.html](260824_dempsey_dear_vcs_just_give_up.html) | エッセイ | Dear VCs, Just Give Up — 全編が反語で書かれたVC業界批評（M. Dempsey / Compound） | 2026-08-18 | 2026-08-24 |
| [260731_situational_awareness_aschenbrenner.html](260731_situational_awareness_aschenbrenner.html) | エッセイ | Situational Awareness（状況認識）— L. Aschenbrenner エッセイ深掘り分析 | 2024-06 | 2026-07-31 |
| [260721_pivot_tech_right_mishima.html](260721_pivot_tech_right_mishima.html) | YouTube | なぜテック右派は三島由紀夫に惹かれるのか — 日本2050（PIVOT・先崎彰容） | 2026-06 | 2026-07-21 |
| [260709_panasonic_dc_cooling.html](260709_panasonic_dc_cooling.html) | 記事 | パナソニックHD、DC冷却の新技術 — 消費電力60%減（吸収式チラー・日経） | 2026-07-09 | 2026-07-09 |
| [260709_pivot_cultural_anthropology.html](260709_pivot_cultural_anthropology.html) | YouTube | 世界のエリートはなぜ文化人類学を学ぶのか（PIVOT BUSINESS・大川内直子） | 2026-07-02 | 2026-07-09 |
| [260707_pivot_us_midterms_maga.html](260707_pivot_us_midterms_maga.html) | YouTube | MAGA分裂と隠れトランプ — 2026中間選挙（PIVOT） | 2026-07-06 | 2026-07-07 |
| [260707_pivot_inpex.html](260707_pivot_inpex.html) | YouTube | INPEXの正体 — 4兆円LNGと脱炭素（PIVOT・提供INPEX） | 2026-06-24 | 2026-07-07 |
| [260706_pivot_semiconductor_industry_map.html](260706_pivot_semiconductor_industry_map.html) | YouTube | 半導体産業の業界研究（インダストリーマップ2026・PIVOT CAREER） | 2026-07-04 | 2026-07-06 |
| [260705_pivot_sovereign_ai_1tn.html](260705_pivot_sovereign_ai_1tn.html) | YouTube | 日の丸AIに1兆円 — 国産AIは本当に可能か（PIVOT） | 2026-07-02 | 2026-07-05 |
| [260705_pivot_us_china_ai_energy.html](260705_pivot_us_china_ai_energy.html) | YouTube | 米中AI競争 主戦場は電力・エネルギーへ（PIVOT） | 2026-06-30 | 2026-07-05 |
| [宇宙ビジネス・マップ](../../01_business_ideas/260621_space_business/260621_space_business.html) | 自作 | 宇宙ビジネス・マップ — Space Market Map（事業構想 / ネット調査ベース） | 2026-06-21 | 2026-06-21 |
| [260602_patrick_collison_reading.html](260602_patrick_collison_reading.html) | YouTube | Patrick Collison — 読書論 | 2018-05 | 2026-06-02 |
| [260416_dwarkesh_jensen_huang.html](260416_dwarkesh_jensen_huang.html) | Podcast | Dwarkesh × Jensen Huang（NVIDIA CEO） | 2026-04-15 | 2026-04-16 |
