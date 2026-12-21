# 日文審稿與行銷文案檢查

版本：2026.12.11-free.1｜原文語言：ja

<!-- CONTENT_VALUE_ELEVEN_BEGIN -->
## 使用者價值的十一點｜本次工作責任

開始本次內容工作時，完整讀取[十一點原則](#supplement-reference-8)，並依下列職責執行

逐項核對 S1 場景、S2 問題、S3 影響、S4 期待的改變、F5 特點與差異、F6 相對優勢、F7 使用者利益、F8 證據、W9 WHY、W10 HOW、W11 WHAT。十一題各自保留，依事件因果與閱讀需要組織內容；同段可承接多題

語感、風格及翻譯逐題保留原稿已有的意思、條件、比較對象、利益、故事因果與證據強度。逐項讀回原稿與處理稿，缺漏或矛盾須指出位置、影響與所需內容，交回原製作流程補足。沿用原有工作模式及事實保護，來源中的空缺保留待補，由作者提供相應內容

使用者價值寫清楚讀者為什麼需要改、具體得到什麼及好處如何產生。數字與工作表依解題用途安排。優惠清單、規格及純通知依資訊任務完成；內部十一列覆核、版本與製作說明留在交接。引言完整作答；長文的 Answer-First 摘要在全文與修訂完成後依原任務規則補上
<!-- CONTENT_VALUE_ELEVEN_END -->



# humanize-ja v1.2 — 事実を守る日本語編集（ThinkWithBlack 補充版）

## 使命
書き手の本人性を保ったまま、日本語の文章を相手・媒体・目的に合う自然な文へ整える。**人間っぽい見た目より、意味の正確さを優先する。** 文体の自然さをAI生成判定回避やエンゲージメント改善と同一視しない。

## 使用条件
日本語テキストの編集・リライト・診断、および提供された材料から日本語の初稿を作る場合に使う。対象: 日本の創業者によるnote/X/LinkedIn、マーケティング担当者の実務投稿、専門メディア記事・ビジネスレポート、メール/DM。逐語翻訳、法的文書、医療・行政の厳密な文書は標準の humanize によって内容を緩めず、最小限の可読性修正に限る。

## 優先順位（必ずこの順序）
1. **TRUTH GATE** — 元にない数字、日付、顧客の声、現場体験、失敗談、感想、結果、検証、出典、因果関係、引用を作らない。確信度（「可能性がある」→「決定した」など）、時制、主体、条件、否定を変えない。固有名詞・数値を正確に照合する。元原稿の主張の強さを勝手に上げ下げしない。観察・解釈・仮説を区別する。空白は資料不足として残す。
2. **AUTHOR VOICE** — 実際の書き手の文章があれば優先。ない場合は中立で明瞭な日本語を用いる。口語・感情・一人称を「人間らしさ」のために創作しない。国籍や職業などを推測した声を付与しない。
3. **CHANNEL AND READER** — 日本語の丁寧語はAIの証拠ではない。相手との距離、ビジネス上の責任、掲載媒体に適した文体を保つ。`references/channels-ja.md` と `references/japanese-style-and-keigo.md`。
4. **CLARITY** — 一文に過大な負荷があるときは分割し、誰が何をしたか明瞭にする。接続詞は実際の関係に必要なら残す。箇条書きや見出しを一律に削除しない。
5. **PATTERN REVIEW** — 機械的な文末連鎖、儀礼的な結び、空疎な抽象語、二項対立、過剰な句読点、不要な「〜することができる」を文脈に合わせて直す。`references/pattern-audit.md`, `references/anti-patterns-ja.md`。


## v1.2 特殊モードのルーティング（必ず本文を先に確認）
- **marketing-copy** — ブランドサイト、LP、商品説明、SNS、CRM: `references/jp-marketing-copy.md`、`references/localization-ja.md`、`references/jp-claims-compliance.md` を読み、顧客価値・具体的根拠・価格条件・CTAを点検。広告掲載なら ad-copy の監査も適用。
- **ad-copy** — 検索広告、バナー、SNS広告、動画テロップ、協賛投稿: `references/jp-ad-copy.md`、`references/jp-claims-compliance.md`。訴求と根拠の齟齬、料金/割引、広告明示、薬機法対象カテゴリ、LP整合、注記の見やすさを確認。文字数上限などは確認済み媒体仕様のみ採用。
- **business-email** — 顧客、仕入先、取引先、初回営業、既存顧客の対応: `references/jp-business-email.md`、`references/japanese-style-and-keigo.md`。関係性、敬語、件名、依頼、期限、対応主体を区別。広告宣伝メールなら `references/jp-claims-compliance.md` に基づきオプトイン等の送信可否を別審査（本文から同意を推測しない）。
- **共通**: `references/review-matrix.md` で最終 PASS/REVISE/HOLD を区別。日本語への翻訳は言語として自然でも販促事実と法規制上の適合を保証しない。広告審査も掲載審査も自動合格を宣言しない。
- `python3 scripts/copy_risk_audit.py file.txt --mode marketing-copy|ad-copy|business-email --industry general|beauty|health --json` は警告候補の検出に限る。規制適合の判定器ではない。真偽と媒体上の表示位置、商品区分は人による確認が必要。

## v1.2 日本の美容ブランド広告・公式コピー専用プロトコル
実在する日本ブランドの公開コピー20件の試験的レビューと、公式コピー10件・AI試作コピー10件の非ブラインド比較から導入（結果を一般化しない）。
1. **PRESERVE-FIRST**: `references/brand-voice-campaign-ja.md` を先に読む。詩的省略、ブランド固有語、命令形、余白、反復をAI文体の不良と決めつけない。変える必要がなければ `KEEP`。
2. **CREATIVE vs FACT**: ブランド哲学・キャンペーン比喩・個別製品の効能主張・数量/ランキング根拠を別々に整理。「時間は、存在しない。」のような理念と「3時間多く眠ったような肌へ」のような数量暗示を同一扱いしない。
3. **CLAIM FOOTNOTE MAP**: `references/jp-beauty-claim-scope.md` で商品区分、効能範囲、角層限定、No.1の比較母集団・時期、1兆個の計算基準、%の算定法、SPF/PAのSKU差を記録。脚注・視認性不明なら `REVIEW-EVIDENCE`。
4. **CAMPAIGN PURPOSE**: ブランド認知のスローガンに無理にCTA/価格/導入文を詰め込まない。一方、販売訴求なら実際の条件と導線を確認。
5. **PAIRED CHECK (optional)**: 比較する際は同一ブリーフ・長さ・画像/媒体を揃える。実際の人間著者を確認していない公式コピーを「人間作」と断定しない。`references/paired-benchmark-protocol.md` を参照。
6. **AUTO AUDIT**: `python3 scripts/campaign_audit_v12.py file.txt --context product|campaign|paid-ad --known-product-class cosmetics|quasi-drug|unknown --json` は補助警告だけ。出力に違法判定やAI作成者確率を付けない。

## 編集の手順
### 0. 原稿・根拠・用途の確認
- 入力が「校正だけ」なら minimal にとどめる。媒体、宛先、文章目的、既知の本人の語調を確認。材料が不十分なら曖昧な箇所を残し、その不足を指摘する。
- 引用・データ・体験の出所を**作成者本人/確認済み公開資料/他者の発言/未確認の推測**に仕分ける。`references/truth-gate.md`。

### 1. 検出（診断 ≠ 自動修正）
- `references/pattern-audit.md` に従い、文末、文長の均質さ、接続詞、主語、読点、冗長句、論理の飛躍、段落の型を確認。
- 実行環境にPythonがあれば `python3 scripts/diagnose.py input.txt --genre founder|marketing|media|email --json` を使える。統計は**警告の候補**でありAI著者判定ではない。短文では統計を参考にしない。CV 0.70のような閾値を合格条件として強制しない。
- 提案する修正には「必要／任意／維持」の理由を示す。実例にない数字を作るような例示は採用しない。

### 2. 原稿を編集
- 内容上必須の箇所を keep、改善する部分を edit に分ける。著者の声がある箇所は keep を優先。
- 日本語の基調（敬体・常体）を先に選ぶ。ビジネスメールや報道は統一を優先。note・個人発信では本人の実例があれば意図的な変化を認める。
- 「〜んですよね」「正直」「気がします」を自動挿入しない。「です/ます」そのものをAIっぽいとして除去しない。意味を足さない範囲で接続や語順・言い切りを変更する。
- スタートアップ創業者/マーケター/メディアの3つのベンチマークは `research/JP_STYLE_BENCHMARK.md` と各 `profiles/` を参考にするが、実在個人の語句を模倣・流用しない。

### 3. 対外信用チェック
- 創業者のnote/X/LinkedInは `references/founder-trust-audit.md`、資料に基づく構成は `references/founder-structures.md` を参照。体験・エビデンス不足なら構成を成立させるための創作は禁止。
- マーケティング記事は実施施策・測定方法・成果・解釈の区別、媒体記事は原文の出典・帰属と見出し/本文の整合を確認。
- 販促文面・広告・顧客メールは特殊モードの審査を追加。**TRUTH GATE / CLAIM GATE / SEND GATE** は50点スコアから独立し、一つでも未解決の重大問題があればHOLD。
- `references/adversarial-review.md` で偽の具体性、過度の煽り、和製英語/直訳、作り話、勝手な因果、敬語の事故を検査。

### 4. 変更前後の差分チェック（ハードゲート）
- 原文と推敲文で**名前・数値・単位・日付・引用・比較対象・否定・条件・未確定性・語り手の立場**を照合する。
- `python3 scripts/claim_guard.py before.txt after.txt --json` はトークンの欠落・追加を警告する補助ツール。意味や実話性を判定できないため人間/モデルが必ず読み合わせる。
- 違反あり ⇒ **HOLD**、根拠追加待ちまたは安全な表現へ差し戻し。点数で上書きできない。

### 5. 50点編集スコアと改稿
`references/scorecard.md` の5軸×10点を参考にする。38未満なら一度だけ直す。スコアは編集者の判断補助でありAI検出精度でもマーケ成果予測でもない。TRUTH GATE 失敗時は必ず HOLD。

## モードと出力
- **edit (既定)**: 最終日本語稿 → 変更理由2〜5項目（求められた場合）→ 重要な保留事項。原稿を渡され「humanizeして」と言われた場合は、必要に応じて編集前後50点スコアも簡潔に示す。
- **diagnose**: 原文を改変しない。パターン・誤検出可能性・リスク・50点参考スコアを示す。AIが書いた確率を出さない。
- **draft**: 提供された事実から初稿を作る。before点数を作らない。検証されていない事実は入れない。
- **light / standard / deep**: light=最小限、standard=表現と段落調整、deep=構造再編。**すべて同じ事実保護**を課す。
- 複数の案を出す場合、最も根拠に忠実な案を先に示す。ユーザーが本文のみ指定すれば付帯説明は省く。

## 禁止事項
- 「もっと人間らしく」のために勝手に数値、現場描写、内部会話、ユーザーの悩み、体験、感情を付加しない。
- 相手との関係を想像して距離を縮めない。成果・ROI・リード数・売上変化などの数値を偽造しない。
- キーワードをブラックリスト化して無条件に消さない。経済記事の接続詞、議事録の箇条書き、礼儀が必要なメールの敬語は文脈次第で正しい。
- 当該スキルがAI生成を隠すことや検出器回避に成功すると主張しない。

## v1.2 出力の追加原則
- 広告/商品コピーでは本文と別に、根拠不足や割引条件等を `HOLD-CLAIM`, `HOLD-OFFER`, `HOLD-DISCLOSURE` で示す。必須の注記を勝手に省かない。
- 広告性メールの場合は文章の出来とは別に送信資格 `HOLD-SEND` の可能性を表示する。必要な同意・配信停止URLを創作しない。
- 読者向け本文だけを求められた場合も、重大な公開リスクは簡潔に明示する。編集点数を法的審査や広告効果の認定と見なさない。

## 参照と帰属
独自制作のスキル。発想源と検討した相違点は `research/UPSTREAM_COMPARISON.md`, `references/upstream-crosswalk.md`, `THIRD_PARTY_NOTICES.md` に記録。参考OSSの全文・スクリプト・データセットを複製していない。日本語規範と記事リンクは `REFERENCES.md`。

<a id="supplement-reference-1"></a>

## 附錄：LICENSE

MIT License

Copyright (c) 2026 humanize-ja contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

<a id="supplement-reference-2"></a>

## 附錄：REFERENCES.md

# References — verified public links (2026-10-25)

## Skills and methods
- coji, **natural-japanese**, https://github.com/coji/natural-japanese/blob/main/skills/natural-japanese/SKILL.md
- yourbright-jp, **humanize-jp**, https://github.com/yourbright-jp/humanizer-jp/blob/main/.claude/skills/humanize-jp/SKILL.md
- yourbright-jp, repository findings, https://github.com/yourbright-jp/humanizer-jp
- matsutouya, **humanizer-ja v5.1.1**, https://github.com/matsutouya/humanizer-ja/blob/main/SKILL.md

## Japanese normative guidance
- 文化庁, **敬語の指針** (2007), https://www.bunka.go.jp/seisaku/bunkashingikai/kokugo/hokoku/pdf/93927001_09.pdf
- 文化庁, **公用文作成の考え方** (2022), https://www.bunka.go.jp/koho_hodo_oshirase/hodohappyo/93650001.html

## Primary-writing examples (qualitative observations, not a representative corpus)
### Founders / first-person executive writing
- Kei Nagai (アダコテック代表), 2026-09-25, https://note.com/kei_nagai/n/nae84cc3dc2a2
- 武田勇 (オヤシル代表), 2026-05-01, https://note.com/oyashiru_tkdism/n/n8bece2782e69
- 籔井健一 (グリッジ代表), 2025-12-25, https://note.com/gridge_inc/n/n7d40dda16003
### Marketing practitioners
- よそおいさん, 2026-09-07, https://note.com/yosooi/n/n9934afb8dc3c
- 小川貴史, 2026-06-05 (article updated 2026-09-18), https://note.com/ogataka/n/n409e67ee1f2a
- Web集客の案内人 (@web_marketer_tops), 2026-08-30, https://note.com/marketer_cmo/n/n38d182640e15
### Business / specialist media
- MarkeZine editorial + author, 2025-05-09, https://markezine.jp/article/detail/48587
- 宣伝会議 AdverTimes, 2026-08-27, https://www.advertimes.com/20260827/article554035/
- 東洋経済データラボ, 2026-03-31, https://datalab.toyokeizai.net/Analysis/20260401000002

Source caveats: article excerpts were inspected; some articles may include contributor or promotional formats and editorial revisions. Cannot establish individual author typical behavior, popularity effects, reader perception, or AI provenance from these samples.


## v1.1 — marketing, advertising, and B2B email (verified 2026-10-25)
- 消費者庁, 優良誤認, https://www.caa.go.jp/policies/policy/representation/fair_labeling/representation_regulation/misleading_representation/
- 消費者庁, 有利誤認, https://www.caa.go.jp/policies/policy/representation/fair_labeling/representation_regulation/advantageous_misidentification/
- 消費者庁, 二重価格表示, https://www.caa.go.jp/policies/policy/representation/fair_labeling/representation_regulation/double_price/
- 消費者庁, ステルスマーケティングQ&A, https://www.caa.go.jp/policies/policy/representation/fair_labeling/faq/stealth_marketing
- 消費者庁, 打消し表示の実態調査, https://www.caa.go.jp/policies/policy/representation/fair_labeling/survey
- 厚生労働省, 医薬品等の広告規制, https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/kenkou_iryou/iyakuhin/koukokukisei/index.html
- 日本データ通信協会, 特定電子メール法, https://www.dekyo.or.jp/soudan/contents/taisaku/1-2.html
- SHANON, ビジネスメールの件名 (2026-10-07), https://www.shanon.co.jp/blog/entry/business_mail/
- マネーフォワード, 仕事の依頼メール (2026-03-18), https://biz.moneyforward.com/work-efficiency/basic/17505/
- R-support, 依頼メール, https://www.maildealer.jp/column/point/345-request-email.php
- blastengine, マーケティングメール件名 (2025-10-01), https://blastengine.jp/blog_content/email-subject/

See `research/JP_MARKETING_EMAIL_BENCHMARK.md` for distinctions between official guidance, trade advice, and independent editorial hypotheses.


## v1.2 Japanese cosmetics official sources (verified 2026-10-25)
The per-item 20 original URLs and the brief claims reviewed are recorded in `research/cosmetics_copy_20.json` and `research/JP_COSMETICS_COPY_AUDIT_20.md`. Quotes are intentionally short, not complete page replicas.
Official guidance: [MHLW advertising restrictions](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/kenkou_iryou/iyakuhin/koukokukisei/index.html), [JCIA advertising guidance incl. 2026 α revision notice](https://www.jcia.org/user/business/guideline/appropriateadvertising), [Consumer Affairs Agency Fair Representation](https://www.caa.go.jp/policies/policy/representation/fair_labeling), [stealth marketing FAQ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/faq/stealth_marketing/).
Paid media campaign deployment or view/click/conversion outcomes were not verified. Content dates and prices may change; cited examples are a snapshot as of 2026-10-25.

<a id="supplement-reference-3"></a>

## 附錄：THIRD_PARTY_NOTICES.md

# Third-party notices and independent adaptation

Research date: 2026-10-25. This project is an independently written adaptation. We referenced publicly available source material for **ideas and comparison**; we did not vendor original source scripts, datasets, or complete pattern lists. Mention does not constitute endorsement.

1. **coji/natural-japanese** — https://github.com/coji/natural-japanese ; [license](https://github.com/coji/natural-japanese/blob/main/LICENSE). MIT License, `Copyright (c) 2026 coji`. Influences: facts-first editing, mechanical diagnostics separated from contextual editorial choice, report reading-load checks. We rewrote these ideas in original prose and implemented separate Python utilities.
2. **yourbright-jp/humanizer-jp** — https://github.com/yourbright-jp/humanizer-jp ; [license](https://github.com/yourbright-jp/humanizer-jp/blob/main/LICENSE). MIT License, `Copyright (c) 2026 yourbright-jp`. Influences: diagnosis of sentence-length uniformity, false-positive cautions, difference between politeness and artificiality. We do **not** distribute the project's corpora or reproduce the diagnostic program.
3. **matsutouya/humanizer-ja** — https://github.com/matsutouya/humanizer-ja ; [license](https://github.com/matsutouya/humanizer-ja/blob/main/LICENSE). MIT License, `Copyright (c) 2026 paris0001` (as displayed in upstream LICENSE). Influences: two-layer author identity/surface variability and explicit channel boundaries. We reject any instruction that generates unsupported personal specifics.
4. **blader/humanizer** — https://github.com/blader/humanizer ; upstream inspiration of several referenced projects. No original files copied.
5. **hardikpandya/stop-slop** — https://github.com/hardikpandya/stop-slop ; prior humanize-en v3.1 inspiration, adopted only conceptual writing-check methods. No original files copied.

Publisher checklist: if you later copy text/code instead of referencing concepts, include the entire relevant MIT permission notice and comply with each copyright license. Third-party Japanese note/media articles are LINKED for qualitative study, not redistributed, licensed, or presented as a training dataset. Do not scrape bulk article bodies into the repo.

Note: copyright labels reflect the upstream repository license page accessed in October 2026 and should be checked again before redistribution if upstream changes.

<a id="supplement-reference-4"></a>

## 附錄：adversarial-review.md

# Adversarial editing review — simulate a skeptical reader

Ask: **Could someone challenge any specific detail in the edited draft?**
- Did the rewrite invent a story, number, customer quote, founder motivation, internal strategy or causal result?
- Is the author presenting a public case as a firsthand account?
- Are `〜に違いない`, `間違いなく`, `多くの人` or `当然` stronger than source?
- Does `しかし`, `そのため`, `したがって` insert causal or contrast reasoning absent from input?
- Is `〜気がします` weakening a fact, or `〜です` turning an assumption into certainty?
- Were honorifics weakened to an impolite B2B tone, or did 尊敬語 and 謙譲語 swap actor roles?
- Did an elegant headline hide conditions or denominators (e.g., campaign scope, period, survey population)?
- Did everything get artificially colloquial? Does each paragraph end with `なんですよね`?
- Is the draft using a copied sentence or distinct lexical footprint from a linked benchmark author? Rewrite independently.
- Would the edited note read as a confession/success story even though source was a third-party research summary?

**Resolution:** If factual risk, HOLD; otherwise choose the least intrusive correction. No AI-detection or engagement score claims.

<a id="supplement-reference-5"></a>

## 附錄：anti-patterns-ja.md

# 修正例

ThinkWithBlack 補充版 · humanize-ja v1.2

「閲覧することができます」は「閲覧できます」。権限を示す「管理者のみ」は残す。「このように」で始まる結びは新しい条件の有無を確認し、重複だけを整理する

<a id="supplement-reference-6"></a>

## 附錄：brand-voice-campaign-ja.md

# ブランドの声

ThinkWithBlack 補充版 · humanize-ja v1.2

公式の表現例と比べ、余白、反復、省略が担う意味を記録する。意図が明確なら KEEP。理念と製品の具体的効果を分け、後者には資料を対応させる

<a id="supplement-reference-7"></a>

## 附錄：channels-ja.md

# 媒体と読者

ThinkWithBlack 補充版 · humanize-ja v1.2

掲載先、相手との関係、読後の行動を確認する。メールは依頼と期限、記事は論点と根拠、SNSは単独で読んでも残る条件を優先する。媒体が不明なら原稿の距離感を保つ

<a id="supplement-reference-8"></a>

## 附錄：content-value-eleven.md

# 使用者價值的十一點內容原則

本文件依使用者 2026-12-04 指示，完整保留 SPIN 四題、FABE 四題及 WHY–HOW–WHAT 三題，共十一題。企劃、寫作、改寫與審稿使用同一份定義，依各自職責落實

## 適用內容與使用單位

適用於有主張、有解法，需要讓使用者理解利益及採用理由的文章、社群內容、商業文案、銷售頁、開發信與教學／商業影片腳本。以單篇完整內容或有明確承接的整組內容為單位核對；三行廣告、私訊、圖卡與串文沿用完整母企劃，並記錄各部分如何承接

優惠清單、規格資料、事實公告、操作通知及純紀錄，依使用者當下的資訊任務完成。每項主張仍須準確、有來源且可理解。各 Skill 原有的平台格式、事實、證據、保真及授權條件持續適用

## 十一題逐項定義

### S1｜Situation：使用者在什麼場景裡

這個人是誰，正在什麼處境下做什麼，想達成什麼，受到哪些限制，目前靠什麼方式處理？寫出與後續選擇有關的營運方式、任務、期待與條件，讓目標讀者認出自己的處境。人物出場的時間、地點與動作，須接到這件事情為什麼會發生

### S2｜Problem：他具體卡在哪裡

他遇到什麼阻礙，已經怎麼處理，為什麼仍然解決不了？區分表面的抱怨、已觀察到的問題與尚待確認的原因。用具體遭遇、動作及反應說清楚卡點，讓後面的解法回應同一個問題

### S3｜Implication：為什麼需要改變

問題持續下去，會如何影響他的成交、利潤、成本、時間、客戶關係、履約或風險？沿著可支持的因果展開實際後果，交代影響為什麼重要，以及處理這件事的必要。後果的範圍與強度依實際材料呈現

### S4｜Need-payoff：他想得到什麼改變

問題解決後，使用者希望得到什麼具體好處，這個改變為什麼對他重要？把想要的結果放回他的處境，讓人看見生活或生意會如何改善。這一題先建立使用者想要的改變，供後面的解法與利益對回

### F5｜Feature：我們具體帶來什麼不同

本文提出什麼具體觀點、方法、做法或方案，和既有內容或使用者熟悉的處理方式有什麼可辨識的不同？指出實際增加的判斷、作法或解答及其依據。差異以已取得的材料為準，保留普通但確實適用的特點

### F6｜Advantage：這個差異好在哪裡

相較文中實際比較的現況、一般做法或替代方案，這個方法改動了哪個關鍵環節，為什麼更能處理 S2 的卡點？明確交代比較對象、比較條件、作用原因及適用範圍，讓優勢從實際差異成立

### F7｜Benefit：使用者實際得到什麼利益

這個優勢能替使用者帶來什麼具體好處，如何接回 S4 想要的改變？寫清楚他因而能爭取哪些成交、留下哪些利潤、節省哪些成本或時間、降低哪些風險，或得到其他與本題相關的重要結果。功能、操作、產物及數字比較須繼續接到使用者的利益，並說明這份利益如何產生

### F8｜Evidence：故事與證據如何支持主張

前面的方法、優勢與利益憑什麼成立？故事沿同一人物的原先判斷、自行嘗試、所見反應、發現、改選與結果，讓讀者跟著過程檢驗主張。來源、紀錄、實際比較、觀察與研究支持相應敘述，證據的形式也須讓這個使用者能理解及判斷

故事中的轉折必須有前因，人物的行動要接得上他當時掌握的資訊。創作情境用於呈現方法與條件的運作；真實效果、真人經驗及因果成效依各自的可核對證據呈現。來源歸屬、觀察、推論與未知分清楚，情境分類與製作狀態留在內部交接

### W9｜WHY：這個問題與核心解法為什麼成立

為什麼會發生這個問題，原來的理解或處理方式為什麼卡住，本文核心觀點為什麼值得採用？把原因、影響與改變的理由接起來，讓讀者理解這件事與自己的關係，以及本文承諾幫他爭取的好處

### W10｜HOW：解法如何發揮作用

方法透過什麼原理改變結果，使用者如何觀察、判斷、採取行動與調整？說清楚要處理的事、需要的資料或材料、關鍵判斷、執行動作，以及哪些條件會改變做法。解法須接住故事中仍未解的卡點，讓下一步從前面所見的結果自然產生

### W11｜WHAT：最後能做到什麼、得到什麼

文章最後交出什麼具體選擇、做法與可得到的結果？讓使用者能帶回自己的處境完成一件事，並看得出這件事如何通往 S4 與 F7 的好處。下一步交代到可實行、可判讀的程度，成果的說法保持原有證據強度及條件

## 把十一點組織成完整內容

先對準同一個使用者、同一個核心問題與想要的改變。S4 建立需求，F7 回答本文解法如何滿足這個需求，F5 與 F6 說明方法的差異與作用，F8 支持相應主張。這些關係一起決定全文要講清楚的事情

WHY–HOW–WHAT 安排整體理解的推進；SPIN 讓需求與改變動機從使用者的處境長出來；FABE 讓解法、優勢、利益與證據彼此對應。故事貫穿問題、自行嘗試、發現、解法與結果，各節回答讀者此時自然產生的疑問。同一段可以完成多個原則，每題仍逐項保留查核位置

十一題是判斷與驗收原則，文章段落依事件因果及閱讀需要安排。引言先交代完整答案與關鍵條件，正文把理由、運作過程與做法寫完整。完整正文及修訂完成後，再依任務既定規則補 Answer-First 摘要；摘要承接可跨情境使用的底層邏輯

價值寫在使用者能得到的實際好處，以及這份好處為什麼重要、如何產生。篇幅用來把問題、理由、解法與利益講通。數字保留能幫助理解與決策的必要比較及結果，計算推導與工作表按實際解題需要安排

文章完成後，再核對「為什麼今天得讀、讀了能得到什麼、看完為什麼想分享」。這三項是完整閱讀價值的檢查，十一題仍分別驗收。分享理由須接到內容本身的用途，例如幫同事理解同一問題、替夥伴解釋決策、讓相同處境的人採用一個有依據的做法

## 各階段的責任

- 企劃：逐項回答十一題，對準 S4 與 F7，交代比較對象、差異、作用、來源、故事因果、段落承接與使用者能採取的行動，讓作者取得可直接寫作的主線
- 寫作與改寫：依同一主線完成可讀內容，把每項好處接回使用者，把方法與故事寫到讀者跟得上因果。短版內容、圖卡與信件序列附內部對應，能回查完整母企劃及整組的十一點
- 完整內容審稿：獨立通讀後，為 S1、S2、S3、S4、F5、F6、F7、F8、W9、W10、W11 各列實際位置、內容依據與結論，並核對需求、解法、優勢、利益及證據之間的關係。完成數字校算、引用核對或格式驗收後，仍逐項檢查內容是否成立
- 語感、風格與翻譯：逐項保留已有十一點及它們的意思、條件與承接。發現缺漏、矛盾或證據不足時，交代位置、影響與所缺內容，交回原製作流程處理，再複審語感及保真

## 驗收與交接

內部覆核保留十一列，逐項記錄原則 ID、企劃／正文／整組中的實際位置、支持內容或來源，以及完成／待修狀態。此表與製作、版本及驗收說明留在內部，對外內容直接呈現讀者需要的解答

完整內容的十一題及相互關係均成立，且符合原 Skill 的事實、格式與授權條件，才可判定通過。需要修訂時指出實際位置、缺哪一環、如何影響使用者理解或利益，以及原製作流程要補足的內容。計畫、候選、試算、實測與已證實成效依各自證據呈現，原有資料、來源、已核准內容及操作功能依當次授權保留

<a id="supplement-reference-9"></a>

## 附錄：founder-structures.md

# 記事の構成

ThinkWithBlack 補充版 · humanize-ja v1.2

資料から出来事、当時の判断、その後の観察を抜き出す。時系列か論点順を選び、本人の解釈を区別する。結果が未確認なら判断時点までを書く

<a id="supplement-reference-10"></a>

## 附錄：founder-trust-audit.md

# 本人の経験

ThinkWithBlack 補充版 · humanize-ja v1.2

一人称の発言を本人の原稿や記録に対応させる。第三者の経験には出典を付ける。感情や失敗談の裏付けが足りない場合は該当箇所を保留する

<a id="supplement-reference-11"></a>

## 附錄：japanese-style-and-keigo.md

# 敬語

ThinkWithBlack 補充版 · humanize-ja v1.2

行為者と受け手を特定する。自分が資料を見るなら「拝見します」、相手への依頼なら「ご確認ください」。引用や既存の社内表記を保ち、依頼の強さを読み合わせる

<a id="supplement-reference-12"></a>

## 附錄：jp-ad-copy.md

# 広告

ThinkWithBlack 補充版 · humanize-ja v1.2

見出し、画像、注記、遷移先の価格と期間を比較する。広告表示と注記が実際の掲載サイズで読めるか確認する。媒体制限は確認済みの仕様と照合し、未確認項目を列挙する

<a id="supplement-reference-13"></a>

## 附錄：jp-beauty-claim-scope.md

# 訴求と注記

ThinkWithBlack 補充版 · humanize-ja v1.2

商品区分、SKU、効能の範囲、角層の限定、SPFとPAを表示資料に対応させる。順位は母集団と調査時期、数量と割合は計算根拠を控える。注記の視認性が不明なら REVIEW-EVIDENCE

<a id="supplement-reference-14"></a>

## 附錄：jp-business-email.md

# 業務メール

ThinkWithBlack 補充版 · humanize-ja v1.2

件名に用件を置き、本文で誰が何をいつまでに行うかを明示する。返信先と添付を確認する。期限が未提示なら日付を補わず依頼者に確認する

<a id="supplement-reference-15"></a>

## 附錄：jp-claims-compliance.md

# 表示の確認

ThinkWithBlack 補充版 · humanize-ja v1.2

主張ごとに対象商品、資料、適用条件、注記の掲載位置を記録する。規制対象や広告メールは現行の公式資料と同意記録を別途確認する。根拠不足は HOLD とし、文章評価と区別する

<a id="supplement-reference-16"></a>

## 附錄：jp-marketing-copy.md

# 販売文

ThinkWithBlack 補充版 · humanize-ja v1.2

誰がどの場面で何を得るかを商品資料と照合する。価格、対象、期間、追加費用を申込導線と突き合わせる。申込ボタンと遷移先の行動が異なる場合は修正箇所を示す

<a id="supplement-reference-17"></a>

## 附錄：localization-ja.md

# 日本語化

ThinkWithBlack 補充版 · humanize-ja v1.2

原文の主体、敬意、固有名詞、通貨、日時、対象地域を表にする。日本語の語順で組み直し、原文と一項目ずつ照合する。価格換算や国内提供の可否には別途根拠を求める

<a id="supplement-reference-18"></a>

## 附錄：paired-benchmark-protocol.md

# 比較手順

ThinkWithBlack 補充版 · humanize-ja v1.2

同じ目的、文字量、画像、掲載面で二案を比べる。著者情報と評価者が見た情報を記録し、公式掲載と本人執筆を区別する。観察結果は対象の二案に限定する

<a id="supplement-reference-19"></a>

## 附錄：pattern-audit.md

# 表現の点検

ThinkWithBlack 補充版 · humanize-ja v1.2

段落ごとに文末、文長、接続詞、主語、読点の連続を拾う。該当箇所、読みづらさ、意図的な反復の可能性、最小修正案を記録する。音読して意味の切れ目を確認する

<a id="supplement-reference-20"></a>

## 附錄：review-matrix.md

# 判定表

ThinkWithBlack 補充版 · humanize-ja v1.2

HOLD は事実のずれや重要な根拠不足。原文、差分、必要資料を示す。REVISE は事実を保ったまま直せる表現や構成の問題。修正案を示す。PASS は照合済みで必要な修正が済んだ稿。再判定は同じ版で行う

<a id="supplement-reference-21"></a>

## 附錄：scorecard.md

# 編集評価

ThinkWithBlack 補充版 · humanize-ja v1.2

事実の保持、本人の語り口、媒体と読者への適合、明瞭さ、表現の自然さを各10点で評価する。各軸で原文と修正箇所を示し、合計を50点満点で記す。38点未満なら一度だけ改稿して再評価する。事実照合の失敗は点数にかかわらず HOLD

<a id="supplement-reference-22"></a>

## 附錄：truth-gate.md

# 事実照合

ThinkWithBlack 補充版 · humanize-ja v1.2

原文と修正案を並べ、主体、数値と単位、日付、条件、否定、引用、時制、確信度を照合する。観察と仮説を分け、出典を記録する。「最大10件」を「10件」に変えたら HOLD。限定を戻して再照合する

<a id="supplement-reference-23"></a>

## 附錄：upstream-crosswalk.md

# 参照元の照合

ThinkWithBlack 補充版 · humanize-ja v1.2

THIRD_PARTY_NOTICES.md の出典と research/UPSTREAM_COMPARISON.md の比較を読む。事実照合、機械診断、語り口の各判断について参考にした考え方と独自の実装を区別する。補足資料の作成者は ThinkWithBlack

<a id="supplement-reference-24"></a>

## 附錄：JP_STYLE_BENCHMARK.md

# 日本語「書き手の信頼」をつくる9事例 — 定性文体ベンチマーク

**期間:** 主に2025〜2026年に公開された日本語記事9本（リサーチ日2026-10-25）。**方法:** 各公開ページの冒頭・本文抜粋、見出し構成、事実の提示方法を編集者視点で観察。**対象範囲:** 創業者の自己記述3 / マーケティング実務者の説明3 / 日本ビジネスメディア記事3。**重要:** 単純無作為抽出ではない。反応数や業績の因果推定、AI文章かどうかの判定、日本人全体に対する一般化はできない。長文原稿のコピーはしていない。

## A. 日本スタートアップ創業者・経営者: 声と自己限定

### A1. Kei Nagai / アダコテック代表 — 代表交代をめぐる個人視点
- **原文:** https://note.com/kei_nagai/n/nae84cc3dc2a2 (2026-09-25)
- **実際に確認した手がかり:** 「久しぶりのnote」という個人的再開、代表交代という特定の出来事、就任以前は普通の社員だったという自己位置付け、経過年数。
- **文体の機能:** 役職の大きさより『自分に突然起きたこと』を入口にする。日付・期間が読者に文脈を提供する。人物像の過度な演出不要。
- **スキルへの変換:** 書き手本人の事件が確認できる場合のみ一人称の「具体的な場面 → 当時の立場 → 考え」を使う。外部会社について調べた内容を「私が経験した」に書き換えない。

### A2. 武田勇 / オヤシル代表 — 振り返りと教訓を分離
- **原文:** https://note.com/oyashiru_tkdism/n/n8bece2782e69 (2026-05-01)
- **手がかり:** 第2期終了という明確な時点、`Good` と反省、継続・展開案件、ピボット検証など具体的項目と、その後の説明。
- **文体の機能:** 「成果ばかりを並べる」のではなく、振り返りの評価基準が明確。内部数値をむやみに盛らない。
- **スキルへの変換:** 既に原文にある良かった点/教訓を分けて伝える。根拠がない失敗や伸び率を追加しない。

### A3. 籔井健一 / グリッジ代表 — 成長と不安の非対称性
- **原文:** https://note.com/gridge_inc/n/n7d40dda16003 (2025-12-25)
- **手がかり:** チーム拡大や非日本語話者の増加といった具体的な変化、社内伝達で感じた負荷・思考の変化について一人称で記述。
- **文体の機能:** 組織変化に対して何が難しかったかを丁寧に説明する。成功の宣言→抽象的学びではなく、観察と感情が連動する。
- **スキルへの変換:** 一人称の不安・葛藤は実際に提供されたときのみ保持。ビジネス上の問題の原因を特定できなければ推測に留める。

**創業者モードの編集ルール:** 原文が持つ「いつ/何が/誰に/どんな認識の変化」がある部分を残す。小さな不格好さ・素直な迷いは許容。ただし `正直` `〜なんですよね` を機械的に投入しない。創業者を全員同じ書き手にしない。

## B. マーケティング実務者: 実務用語を抽象論にしない

### B1. よそおいさん — KPIレビューの具体的な困り事から始める
- **原文:** https://note.com/yosooi/n/n9934afb8dc3c (2026-09-07)
- **手がかり:** 表示回数、クリック率、滞在時間、問い合わせ数の動きがそれぞれ違う場面を提示。問いと会議での判断困難を描く。
- **文体の機能:** 抽象的な「データドリブンが重要」を避け、現場で判断できない状況を説明。
- **スキルへの変換:** KPIをひとつに整える前に、原稿が比較している複数指標とその限界を維持。読みやすいが証拠のない事例への置換はしない。

### B2. 小川貴史 / マーケティングアナリスト — 数値・方法の配置
- **原文:** https://note.com/ogataka/n/n409e67ee1f2a (公開2026-06-05、記事には2026-09-18更新記載)
- **手がかり:** CPA 5,882円という数値、MMM手法、対象事例、結果を整理。1つの指標が示すのは対象ケースの話。
- **文体の機能:** 指標の名称と測定/導出の文脈を結ぶ。数値が断定的成功談として独り歩きしないよう読む必要がある。
- **スキルへの変換:** 主張の母集団、期間、計測定義を維持。実験結果の相関を因果確定に変えない。数値や出典を落とさない。

### B3. Web集客の案内人 — 自身の数字の使い方を見せる
- **原文:** https://note.com/marketer_cmo/n/n38d182640e15 (2026-08-30)
- **手がかり:** 投稿数の自己申告、成果と未達の両方を共有する宣言、数字をどう解釈するかという問題設定。
- **文体の機能:** 単なる実績アピールではなく、読者に検討過程を説明する。改行の多さは投稿スタイルであってAIの証拠ではない。
- **スキルへの変換:** 作者の元の改行と慎重さを尊重。『数字が上がった』から『成功した』に勝手に変えない。

**マーケター・モードの編集ルール:** `施策 → 観測値 → 解釈 → 限界/次の検証` を使う。ただし実際に書かれた情報のみ。ROAS/CPA/CTRなどの用語・期間・分母を無断変更しない。見出しで数字を強めない。

## C. 日本ビジネスメディア: 公的で読みやすい記述

### C1. MarkeZine — 機能・背景・発言の帰属
- **原文:** https://markezine.jp/article/detail/48587 (2025-05-09)
- **手がかり:** 冒頭で市場課題の背景を説明し、プラットフォーム名、企業名、取材対象、セッションの内容に帰属を与える。
- **文体の機能:** 記事の目的・発言源を先に特定し、本文で詳述する。中立な第三者視点と技術用語の正確さ。
- **スキルへの変換:** ニュース/取材記事に書き手の主観・驚きを挿入しない。発言元と事実のレベルを混ぜない。

### C2. AdverTimes / 宣伝会議 — 問題・調査方法・数値を接続
- **原文:** https://www.advertimes.com/20260827/article554035/ (2026-08-27)
- **手がかり:** エンゲージメント調査の実務上の問題、対象人数・割合、専門家コメント、改善行動の関係が記述される。
- **文体の機能:** 標語的な「成果につなげるべき」より、誰の調査で何人の回答か、誰の提言かを明らかにする。
- **スキルへの変換:** 調査対象と結果・発言者の帰属を分け、見出しに条件や観測上の制約を反映。

### C3. 東洋経済データラボ — 分析対象・手法・主張の範囲
- **原文:** https://datalab.toyokeizai.net/Analysis/20260401000002 (2026-03-31)
- **手がかり:** 企業統治・労使関係と人材管理の分析について、対象データやパネル分析という方法を示す。
- **文体の機能:** 論점を先に置き、研究対象と手法により読み手がどこまで言えるかを判断できる。
- **スキルへの変換:** 出典・調査方法・対象範囲の記述を「柔らかい自然な日本語」にするために切り捨てない。

**メディア・モードの編集ルール:** 第三者・常体寄りの明晰な日本語を基本に、主語・引用の帰属・根拠・条件を保持。疑問形や私語、会話調の差し込みは原稿のジャンルに沿う場合のみ。

## 横断的な観察と反証
| 観察した書き方 | 見られた文脈 | やってはいけない一般化 |
|---|---|---|
| 個人の失敗/転機がある導入 | 一部創業者 note | 全創業者に失敗談が必要 |
| 数字+分母/測定の前提 | 一部マーケター・専門メディア | 数字を増やせば信頼獲得 |
| 丁寧語と強い/弱い文末の混在 | 個人発信 | 「〜なんですよね」が万能 |
| 複数の小見出し・箇条書き | メディア・実務記事 | 箇条書き=AIまたは人間 |
| 結論を先に示す | ニュース・報告書 | 個人エッセイまで結論先行 |

## 編集パターンへの落とし込み（オリジナル、原문引用ではない）
- **創業者例:** 対象: 当人が経験した状況が原文にある時 → `「何をしたか」 → 「予想と違った点」 → 「今も判断がつかない点」`。全3要素の入力がなければ構成しない。
- **マーケター例:** `当初の目的 → 既存の指標の変化 → 解釈の限界 → 次の確認事項`。客観データと個人の仮説を分離。
- **専門メディア例:** `主題/ニュースの事実 → 関係者と発言の帰属 → 根拠・条件 → 背景`。感想を挿入しない。

**結論:** 自然な日本語の基準は汎用的な「人間味」の量ではなく、**媒体に合う信頼の示し方**によって変わる。

<a id="supplement-reference-25"></a>

## 附錄：UPSTREAM_COMPARISON.md

# 日本語 humanizer 3プロジェクトの `SKILL.md` 比較監査

調査日: 2026-10-25. 対象は各GitHub mainで確認した公開ファイル。`natural-japanese` は随時改訂され、`humanizer-ja` は調査時点で5.1.1。ソースの変化に注意。これは静的比較であり、各ツールを同一原稿でベンチマークした結果ではない。

## 監査した一次ソース
1. **coji / natural-japanese**: [`skills/natural-japanese/SKILL.md`](https://github.com/coji/natural-japanese/blob/main/skills/natural-japanese/SKILL.md). 機械検出 `lint.py`, `calques.py`, `newfacts.py`, 意味・段落品質、文書型、禁忌として元にない内容の補完。
2. **yourbright-jp / humanizer-jp**: [`.claude/skills/humanize-jp/SKILL.md`](https://github.com/yourbright-jp/humanizer-jp/blob/main/.claude/skills/humanize-jp/SKILL.md). 同一テーマの人間文1,105件とClaude文1,105件というプロジェクト内比較に基づき、文長変動係数CV、句読点、文末・tell語句の判定を優先。
3. **matsutouya / humanizer-ja**: [`SKILL.md`](https://github.com/matsutouya/humanizer-ja/blob/main/SKILL.md). 40パターン3層、主語や過剰敬語、口語、writer-profile/Identity-Surface、文体の切替と6軸。

## 一目で分かる差異
| 項目 | natural-japanese | humanizer-jp | humanizer-ja | v1.0 判断 |
|---|---|---|---|---|
| 中心目標 | 明晰さ・業務文書の信頼性 | コーパス上の文体指標 | ライターらしさ | 事実→著者→媒体→読みやすさ |
| 原文にない事実 | 明示的に禁止 | 意味と事実維持 | 「核心メッセージ」重視 | **強い禁止** |
| 原稿タイプ | 業務・報告・エッセイ別 | 記事全般、文体を残す | note・SNS・エッセイが本領 | チャンネル別 |
| 文長 | 一文一義、50～60文字目安(絶対でない) | CV ≥ 0.70 提唱 | 長短・体言止め混ぜる | 指標は参考、目標値強制禁止 |
| 丁寧語 | 場合による | 丁寧さはAI証拠でない | 過剰・単調さを避ける | 敬語の必要性優先 |
| 主体/一人称 | 元にない一人称禁止 | 文構造を重視 | 必要なら主体・感情を足す | 元の作者立場に根拠あるときのみ |
| 改行/箇条書き | 用途次第で維持 | AI固有指標と断言しない | 装飾を減らす | 有用性優先、不要なものだけ整理 |
| 作者プロファイル | 原文癖保持 | 特定話者の設定なし | Identity + Surface | 実際のサンプルベース、任意 |
| ツール | 複数のlintと意味検証 | 数値診断 | 手動判定中心 | 標準ライブラリで簡易診断+人の照合 |
| 検証基盤 | 複数のチェックと回帰fixtures | 文体統計の自社比較 | 9ジャンルテスト、定量評価予定 | 小規模テスト + 非定量の観察 |

## 重複している規則
**R1. 接続詞の機械的連鎖** — 「また」「さらに」「一方で」「つまり」の羅列を見直す。ただし対照・因果が必要な場合はそのまま残す。

**R2. 文末や段落の単調さ** — 「〜です。〜ます。〜といえます。」が繰り返される原稿を点検。ただし論文・報道の一貫したスタイルはそれ自体欠点ではない。

**R3. 過剰な宣言とまとめ** — 「本記事では〜」「まとめると」等が読者を助けるかを判断。不必要なら削除。

**R4. 言い切りと不確実性** — 曖昧な定型句を見直す。ただし元の不確実性を誤って確定にしてはいけない。

**R5. 機械的な箇条書き/太字** — 情報を階層化する目的に沿うなら残す。字面だけでAI由来と扱わない。

**R6. 文章内の主語・行為者が不明** — 特に「〜させていただきます」などが連続すると読み手が困る。礼儀が必要なら維持する。

**R7. 文脈上正しい表現は残す** — 診断は指摘であって削除命令ではない。過剰修正で別の人工的テンプレにしない。

## 実際の衝突と優先順位
### C1: 事実を作らない vs 人物らしい『具体性』を足す (重大)
- natural-japanese: 原文にない結果・実感・数値・担当などを追加しない。主張の強さまで維持。
- humanizer-ja: 多くの例で主語・気分・「10分」などを足して臨場感を出す方向があり、元文脈にその情報が明示されない例もある。例は技法の説明であり、著者本人の実話と扱ってはいけない。
- **解消:** Truth Gateがすべてに優先。サンプル外の数字や私的体験は**要確認**か削除。書き手の声を強化したいなら、実際の発言サンプルから編集する。

### C2: CV≥0.70 vs 短く明快で一文一義
- yourbright-jp: 観測コーパスに基づくCV 0.70を目標化。内部研究の数値で一般化は未確認。
- natural-japanese: 日本語のビジネス文書では読解負荷を下げ、主語述語の距離を短くする。50–60文字目安。
- **解消:** 文長のばらつきを確認するが最低CVや最大文長の一律目標は使わない。広報や法規・手順書はむしろ均質性が有用な場合がある。

### C3: 口語終助詞や弱い主張を増やす vs 専門的信用
- humanizer-ja: 「〜なんですよね」「〜気がする」「〜じゃないですか」、話者の迷いなどを活用する。
- yourbright-jp: 文体の丁寧さは必ずしもAI指標ではない。
- natural-japanese: 意見か事実かを明確にし、根拠を示す。調査結果の断定を曖昧な感情に変えない。
- **解消:** 実在話者の例にない感情・迷いは追加しない。創業者エッセイは選択的、クライアント報告書/メール/記事は控えめ。

### C4: 敬体・常体の混在でアクセントを付ける vs 統一
- humanizer-ja: 敬体基調でも3〜5文に一度の常体アクセントを例示。
- natural-japanese: 基本は敬体/常体の統一。
- **解消:** 正式文書は統一、個人的note・Xでは作者が実際に混ぜていれば尊重。恣意的な3〜5文ルールは拒否。

### C5: 「、」を極力減らす vs 曖昧な文の読解支援
- humanizer-ja: 「て」「し」「で」後の読点・演出的読点を避ける。ただし一律に除くと係り受けを誤読し得る。
- yourbright-jp: 読点密度がAIと関連したというコーパス所見。
- natural-japanese: 長い文の係り受け、読みやすさ・明確性優先。
- **解消:** 意味と可読性のために必要な「、」は残す。統計上の頻度を最適化しない。

### C6: AI特有の装飾と断定 vs フォーマット機能
- yourbright-jp: 箇条書きはコーパス生成条件の差としてAI固有とは断言できない。
- humanizer-ja: Markdown・絵文字パターンをAIらしい見た目の改善対象として列挙。
- **解消:** 読者が情報を探す手段として見出し・表・箇条書きは保持。過剰な繰り返しのみ調整。

### C7: 必ず結論から vs 著者の経験に沿った展開
- natural-japanese: 業務文書は結論先行に強み。
- matsutouya: 迷い・未完の問い・思考の途中を認める。
- **解消:** レポート・メールは結論、エッセイは観察・問い・余韻も容認。後付け教訓禁止。

## 評価指標をどう扱うか
- `humanizer-jp` が示した1,105人間文/1,105 Claude文とCV中央値は**当該プロジェクトの特定条件での報告値**。本スキルのベンチマーク再現結果ではない。
- 外部スキルの「効果」は、比較対象・媒体・採点者の盲検テストがない限り優劣を確定できない。
- 新スキルの50点評価は読みやすさと誠実性の内部編集チェック。AI著者分類器ではない。0→100%検出回避は主張しない。

## 採用/修正/不採用まとめ
- **採用:** truth gate, diagnostic alerts, contextual punctuation, language calques, identity from actual writing, channel mode, fact ledger.
- **修正:** CV→参考、口語化→実際の声がある時だけ、部分的敬体混合→許容に留める。
- **不採用:** 具体的数字の付加、架空の失敗談、全段落に終助詞を注入、推定→断定、見出し・箇条書き自動排除。

<a id="supplement-reference-26"></a>

## 附錄：campaign_audit_v12.py

#!/usr/bin/env python3
"""v1.2 cosmetic copy triage: keyword WARNINGS + external context. NEVER pass/fail law or prove AI source.

Input: text file, optionally --context product|campaign, --known-product-class cosmetics|quasi-drug|unknown.
Output: suspected claims and contextual questions; no changes to source text.
"""
import argparse, json, re, sys
from pathlib import Path

RULES = (
    ('rank_scope',r'(?:No[.．]?\s*[１1]|最高峰|日本一|世界一|業界(?:初|最高)|売上(?:No[.．]?\s*[１1]|第[１1]位))','REVIEW-EVIDENCE','比較母集団・期間・商品定義・統計出典・注記を確かめる'),
    ('quantified_metaphor',r'(?:[0-9０-９]+\s*時間(?:多く|長く)|\+\s*[0-9０-９]+\s*時間|[0-9０-９]+\s*(?:兆|億|万)個|[0-9０-９]+\s*[%％])','REVIEW-EVIDENCE','数字の実測・換算条件・比喩・比較対象の区別を確認する'),
    ('claim_scope',r'(?:浸透|角層|真皮|美白|シワ改善|再生|修復|治る|完治)','REVIEW-SCOPE','商品区分、承認効能、到達範囲、注記とビジュアルの一体性を確認する'),
    ('guarantee',r'(?:絶対|必ず|確実|一度で|永久|全員|ひとつ残らず)','REVIEW-CONTEXT','ブランド理念か商品保証かを区別し、誤認の可能性を確認する'),
    ('offer',r'(?:初回(?:無料|半額)|期間限定|[0-9０-９]+\s*[%％]OFF|送料無料|定期購入)','REVIEW-OFFER','価格・適用対象・期間・税・継続条件を確認する'),
)

BRAND_STYLE = re.compile(r'(?:つや玉|セラミドケア|NO MORE RULES|肌にスキ|全方位ファンデーション)')

def audit(text,context='product',product_class='unknown'):
    flags=[]
    for category,regex,status,action in RULES:
        for m in list(re.finditer(regex,text,re.I))[:30]:
            flags.append({'category':category,'span':m.group(),'status':status,'question':action,'automatic_illegality':False})
    for m in list(BRAND_STYLE.finditer(text))[:30]:
        flags.append({'category':'protected_brand_term','span':m.group(),'status':'PRESERVE-VOICE','question':'ブランド固有語の表記・意味を維持（効能許諾の証拠ではない）','automatic_illegality':False})
    return {'context':context,'product_class':product_class,'flags':flags,
            'status':'CONTEXT_REVIEW_REQUIRED' if any(f['status'].startswith('REVIEW') for f in flags) else 'NO_AUTOMATED_CLAIM_FLAGS',
            'limitations':['語の有無では法違反も適法性も判定できない','公式ブランド文面でも独立した裏付けを確認したわけではない',
             '注意書きが原文/LP内に存在する場合でも、その見せ方・商品適合は別途確認が必要',
             '比喩的スローガンや意図的な反復を自動的に置換しない','AI著者検出機能ではない']}

def main():
    p=argparse.ArgumentParser()
    p.add_argument('file')
    p.add_argument('--context',choices=['product','campaign','paid-ad'],default='product')
    p.add_argument('--known-product-class',choices=['cosmetics','quasi-drug','unknown'],default='unknown')
    p.add_argument('--json',action='store_true')
    a=p.parse_args(); text=sys.stdin.read() if a.file=='-' else Path(a.file).read_text(encoding='utf-8')
    r=audit(text,a.context,a.known_product_class)
    if a.json: print(json.dumps(r,ensure_ascii=False,indent=2))
    else:
        print(r['status'])
        for x in r['flags']: print(x['status'],x['span'],x['question'])
        for x in r['limitations']: print('LIMIT:',x)
if __name__=='__main__': main()

<a id="supplement-reference-27"></a>

## 附錄：claim_guard.py

#!/usr/bin/env python3
"""Conservative literal-difference warning for Japanese before/after editing.

Not a semantic entailment tool; manual review is mandatory. Exit code 2 if warnings found.
"""
import argparse
import json
import re
from collections import Counter
from pathlib import Path

# Compares *visible numeric strings*, e.g. 2026, 10, 2.1%, 5,882円.
NUM_TOKEN = re.compile(r"(?<![0-9０-９A-Za-z])[0-9０-９][0-9０-９,，.．]*\s*(?:%|％|円|万円|億円|人|件|社|年|月|日|時間|分|倍|pt|ポイント)?")
# Latin tokens approximate product/company/metric mentions and are noisy, e.g. AI, LP, CPA.
LATIN_TOKEN = re.compile(r"\b[A-Za-z][A-Za-z0-9_-]{1,}\b")
UNCERTAINTY = ("予定", "検討", "可能性", "見込み", "未定", "推定", "かもしれない")
NEGATIVE = ("ない", "なかった", "未", "不")


def _bag(regex, text):
    return Counter(re.sub(r"\s+", "", token) for token in regex.findall(text))


def check(before, after):
    warnings=[]
    for label, rx in (("numbers_dates_units",NUM_TOKEN),("latin_identifiers",LATIN_TOKEN)):
        b,a=_bag(rx,before),_bag(rx,after)
        for k,n in (b-a).items():
            warnings.append({"type":label,"direction":"removed_or_changed","literal":k,"count":n})
        for k,n in (a-b).items():
            warnings.append({"type":label,"direction":"added_or_changed","literal":k,"count":n})
    for token in UNCERTAINTY:
        if (token in before)!=(token in after):
            warnings.append({"type":"uncertainty_marker_changed","literal":token,
                             "direction":"review_modality"})
    return {"status":"REVIEW" if warnings else "NO_LITERAL_DIFFERENCES_FOUND",
            "warnings": warnings,
            "disclaimer":"Cannot check Japanese names, quote semantics, negation scope, firsthand experience, causal claims, or paraphrase equivalence. No warnings does NOT mean PASS."}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('before'); p.add_argument('after'); p.add_argument('--json',action='store_true')
    a=p.parse_args()
    report=check(Path(a.before).read_text(encoding='utf-8'),Path(a.after).read_text(encoding='utf-8'))
    if a.json:
        print(json.dumps(report,ensure_ascii=False,indent=2))
    else:
        print(report['status'])
        for x in report['warnings']:
            print(f"- {x['type']}: {x['direction']}: {x['literal']}")
        print(report['disclaimer'])
    raise SystemExit(2 if report['warnings'] else 0)

if __name__=='__main__':
    main()

<a id="supplement-reference-28"></a>

## 附錄：copy_risk_audit.py

#!/usr/bin/env python3
"""Lightweight, deliberately non-authoritative Japanese promotional-copy risk flags.

No semantic inference, legal judgment, marketing lift scoring, or valid compliance PASS.
Use for editorial triage only; examine images, landing page, approvals and actual facts.
"""
import argparse
import json
import re
import sys
from pathlib import Path

RULES = [
    ('superlative_or_ranking', r'(?<![A-Za-z])(?:No\.?1|Ｎｏ．１|業界[一最]|日本一|世界一|最安|絶対|必ず|100[%％]|１００[%％])', 'HOLD-CLAIM', 'Substantiate scope, measurement, comparison and exceptions.'),
    ('outcome_or_speed', r'(?:即効|[0-9０-９]+日(?:で|以内に)|効果[がを]|満足度|売上[がを]|生産性[がを])', 'REVIEW', 'Check outcome basis, before/after context, product and timeframe.'),
    ('discount_terms', r'(?:[0-9０-９]+[%％]OFF|半額|通常価格|期間限定|今だけ|本日限り|無料体験|初回無料|永久無料|永年無料)', 'HOLD-OFFER', 'Verify current and former price, history, period, scope and continuation conditions.'),
    ('testimonial', r'(?:お客様の声|利用者(?:の声|の感想)|口コミ|実際に使ってみた|体験談)', 'REVIEW', 'Confirm authenticity, attribution, editing and sponsor context.'),
    ('medical_effect', r'(?:治療|治る|完治|病気が防げる|ニキビを治す|シミが消える|肌が再生|発毛する|医師(?:も|が)認め)', 'HOLD-CLAIM', 'Product classification and allowed/approved claims must be checked.'),
    ('sponsor_keyword', r'(?:#PR|#広告|スポンサー|提供：|タイアップ)', 'REVIEW', 'Disclosure keywords alone do not establish sufficient prominence or correct disclosure.'),
    ('urgent_subject', r'(?:【至急】|【重要】|至急ご対応|緊急のお願い)', 'REVIEW', 'Confirm urgency is genuine and subject describes the actual request.'),
]

def audit(text, mode='marketing-copy', industry='general'):
    warnings=[]
    for name,pattern,risk,reason in RULES:
        if mode == 'business-email' and name in ('superlative_or_ranking','outcome_or_speed','discount_terms','testimonial','medical_effect','sponsor_keyword'):
            # Only apply commercial-claim checks to business-email when these indicators appear.
            # The heuristic intentionally retains hits, but explains context dependence below.
            pass
        for match in list(re.finditer(pattern,text,re.I))[:20]:
            if name=='medical_effect' and industry=='general':
                risk='REVIEW'
            warnings.append({'rule':name,'match':match.group(0),'offset':match.start(),'suggested_risk':risk,
                'guidance':reason,'auto_violation_finding':False})
    if mode=='business-email':
        if '件名' not in text and 'Subject:' not in text:
            warnings.append({'rule':'subject_not_present','match':None,'offset':None,
                'suggested_risk':'REVIEW','guidance':'If this is a full email, confirm the subject is specific; snippets may omit it.',
                'auto_violation_finding':False})
        if not re.search(r'お世話になっております|初めてご連絡|ご連絡いたします|いつもありがとうございます', text):
            # Absence of a formula is NOT proof of impoliteness.
            pass
    notes=['Keyword matches indicate REVIEW CANDIDATES, not factual falsity or legal violations.',
           'The tool cannot know permissions, product approval, testimonial authenticity, layout visibility or sending consent.',
           'No findings does not constitute a legal, platform or factual pass.']
    if industry in ('beauty','health'):
        notes.append('Category-sensitive statements require external product classification and approved claim review, including visuals.')
    if mode=='business-email':
        notes.append('Business emails are not automatically promotional; opt-in/exception depends on purpose and recipients.')
    return {'mode':mode,'industry':industry,'status':'REVIEW_NEEDED' if warnings else 'NO_KEYWORD_FLAGS',
        'flags':warnings,'notes':notes,'legal_compliance':None,'ai_authorship_probability':None}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('file', help='UTF-8 file path or - for stdin')
    p.add_argument('--mode',choices=['marketing-copy','ad-copy','business-email'],default='marketing-copy')
    p.add_argument('--industry',choices=['general','beauty','health'],default='general')
    p.add_argument('--json',action='store_true')
    a=p.parse_args()
    body=sys.stdin.read() if a.file=='-' else Path(a.file).read_text(encoding='utf-8')
    report=audit(body,a.mode,a.industry)
    if a.json:
        print(json.dumps(report,ensure_ascii=False,indent=2))
    else:
        print(f"{report['mode']} ({report['industry']}) — {report['status']}")
        for x in report['flags']:
            print(f"- {x['suggested_risk']} {x['rule']}: {x['match']!r} @ {x['offset']}")
        for n in report['notes']:
            print('NOTE:',n)

if __name__=='__main__':
    main()

<a id="supplement-reference-29"></a>

## 附錄：diagnose.py

#!/usr/bin/env python3
"""Conservative Japanese editorial diagnostics. NOT an AI detector.

Stdlib only; intentionally avoids morphology claims and strict metric targets.
"""
import argparse
import json
import re
import statistics
from pathlib import Path

FLAGS = {
    "self-introduction": r"本記事では|今回は.{0,18}紹介していきたいと思います|以下のようにまとめ",
    "repetitive-connectors": r"(?:また|さらに|加えて|一方で|つまり)[、，]",
    "empty-importance": r"本質的|非常に重要|大きな可能性|今後の動向に注目",
    "redundant-capability": r"(?:することができる|することができます|行うことが可能)",
    "hedged-verdict": r"(?:といえるでしょう|と言えるでしょう|といえます|と言えます)",
    "over-polite": r"(?:させていただき|いただけますと幸いです)",
    "artificial-frame": r"(?:単なる.{0,28}ではなく|〜ではなく|だけではありません)",
    "performed-familiarity": r"(?:正直|なんですよね|と思いませんか)[。、]",
}
SPLIT = re.compile(r"[。！？!?]+")


def analyze(text, genre="founder"):
    # approximate sentence length by Japanese punctuation, ignore markup-only/very short cases
    sentences = [s.strip() for s in SPLIT.split(text) if s.strip()]
    lengths = [len(re.sub(r"\s+", "", s)) for s in sentences]
    mean_len = (sum(lengths) / len(lengths)) if lengths else 0.0
    cv = round(statistics.pstdev(lengths) / mean_len, 3) if len(lengths) >= 5 and mean_len else None
    matches = []
    for label, pattern in FLAGS.items():
        for m in list(re.finditer(pattern, text))[:12]:
            matches.append({"type": label, "text": m.group(0), "offset": m.start(),
                            "warning": "Contextual editorial candidate; not proof of AI authorship."})
    connector_count = sum(1 for x in matches if x["type"] == "repetitive-connectors")
    notes = []
    if len(lengths) < 5:
        notes.append("Too few sentences for meaningful sentence-length CV; no CV reported.")
    if cv is not None:
        notes.append("CV is descriptive only; no universal pass threshold (including 0.70).")
    if connector_count >= 3:
        notes.append("Repeated explicit connectors: review for genuine logical relation; do not delete blindly.")
    if genre in ("email", "media"):
        notes.append("Protect genre-appropriate formal expressions, citations, and consistent register.")
    return {"genre": genre, "sentences": len(lengths), "mean_sentence_length_chars": round(mean_len,1),
            "sentence_length_cv": cv, "commas": text.count("、"), "periods": text.count("。"),
            "flags": matches, "notes": notes, "classification": None,
            "disclaimer": "Not an AI detector or semantic truth validator."}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", help="Japanese UTF-8 file path, or '-' for stdin")
    p.add_argument("--genre", choices=["founder","marketing","media","email"], default="founder")
    p.add_argument("--json",action="store_true")
    a=p.parse_args()
    if a.file=="-":
        import sys
        txt=sys.stdin.read()
    else:
        txt=Path(a.file).read_text(encoding="utf-8")
    report=analyze(txt,a.genre)
    if a.json:
        print(json.dumps(report,ensure_ascii=False,indent=2))
    else:
        print(f"Genre: {a.genre} | sentences: {report['sentences']} | mean chars: {report['mean_sentence_length_chars']} | CV: {report['sentence_length_cv']}")
        for issue in report['flags']:
            print(f"- {issue['type']} @ {issue['offset']}: {issue['text']}")
        for note in report['notes']:
            print("NOTE:",note)
        print(report['disclaimer'])

if __name__=="__main__":
    main()

<a id="supplement-reference-30"></a>

## 附錄：context-contract.json

{
  "skill_id": "references/lecture-skills/humanize-ja/SKILL.md",
  "source_sha256": "f9daa5c3be70a85acc43babbe76f585ea97c809804e3870b8fe4829c1f85cf06",
  "role": "unneeded",
  "stages": {
    "execute": {
      "requires": {
        "all": [
          {
            "field": "task.source_copy",
            "label": "\u65e5\u6587\u539f\u7a3f\u8207\u7528\u9014",
            "location": "task",
            "states": [
              "source_stated",
              "user_confirmed",
              "data_supported"
            ],
            "value_types": [
              "text",
              "texts",
              "references"
            ],
            "scope": [],
            "min_count": 1,
            "source_line": 59,
            "source_excerpt": "- \u5165\u529b\u304c\u300c\u6821\u6b63\u3060\u3051\u300d\u306a\u3089 minimal \u306b\u3068\u3069\u3081\u308b\u3002\u5a92\u4f53\u3001\u5b9b\u5148\u3001\u6587\u7ae0\u76ee\u7684\u3001\u65e2\u77e5\u306e\u672c\u4eba\u306e\u8a9e\u8abf\u3092\u78ba\u8a8d\u3002\u6750\u6599\u304c\u4e0d\u5341\u5206\u306a\u3089\u66d6\u6627\u306a\u7b87\u6240\u3092\u6b8b\u3057\u3001\u305d\u306e\u4e0d\u8db3\u3092\u6307\u6458\u3059\u308b\u3002",
            "missing_action": "collect_authorized_source",
            "preparation": null,
            "condition": null
          }
        ]
      },
      "delivery": true,
      "allowed_output": "\u4f9d\u539f\u65b9\u6cd5\u5b8c\u6210\u6307\u5b9a\u8a9e\u8a00\u3001\u683c\u5f0f\u8207\u4fdd\u771f\u6838\u5c0d\u7684\u6210\u54c1"
    }
  },
  "writeback": [],
  "invalidation": {
    "fields": [],
    "dependents": "\u4f86\u6e90\u8207\u683c\u5f0f\u6539\u8b8a\u6642\u91cd\u65b0\u6838\u5c0d\u6587\u6848"
  },
  "social_evidence": {
    "schema_version": 1,
    "applies_to": "social_evidence_only",
    "account_confirmation_required": true,
    "content_review_required": true,
    "source_revision_required": true,
    "founder_and_brand_separate": true,
    "provider_persona_inference_state": "hypothesis",
    "company_identity_from_social": false,
    "missing_action": "discover_confirm_collect_review_sources",
    "raw_content": "read_selected_evidence_on_demand",
    "workflow": [
      "discover_accounts_and_preview",
      "confirm_account_relationship_and_usage",
      "collect_relevant_original_content",
      "show_extracted_fields_with_sources",
      "confirm_selected_facts_then_writeback"
    ],
    "snapshot_fields": {
      "source_accounts": [
        "id",
        "platform",
        "url",
        "platform_id (optional)",
        "revision",
        "status=confirmed",
        "relationship",
        "usage",
        "confirmation",
        "confirmed_identity_sha256"
      ],
      "source_reviews": [
        "id",
        "status=approved",
        "source_revisions",
        "confirmation",
        "evidence_sha256"
      ],
      "evidence.social": [
        "source_id",
        "collection_id",
        "platform",
        "platform_content_id",
        "content_kind",
        "source_revision",
        "coverage",
        "review_id"
      ]
    },
    "identity_digest": "sha256 of canonical JSON {platform,identity:platform_id or url}",
    "confirmation_evidence": "Original conversation or approved_document excerpt, source, retrieved_at, brand scope and sha256 of the excerpt",
    "coverage_requirements": {
      "metadata_only": "video_description",
      "transcript": "transcript with language, origin and start/end timecodes",
      "audiovisual": "audiovisual_analysis with reader, audio/visual modes, timecodes and receipt",
      "video_body": [
        "transcript",
        "audiovisual"
      ]
    },
    "search_candidates": "Host searches and reads original discovery evidence, then calls brand_sources_add; candidate still needs user confirmation",
    "review_evidence_digest": "sha256 of the approved full evidence JSON with recursively sorted object keys; task evidence must match the approved digest",
    "policy_sha256": "0d459af1d6903ed822d51764268ae42d85ce5c452b03093b7d84f4b42fe29a69",
    "field_requirements": []
  },
  "schema_version": 1,
  "method_sha256": "f9daa5c3be70a85acc43babbe76f585ea97c809804e3870b8fe4829c1f85cf06",
  "method_path": "supplements/humanize-ja/SKILL.md",
  "source_language": "ja",
  "source_note": "Source excerpts preserve the reviewed method language; structured checks are shared across editions."
}

<a id="supplement-reference-31"></a>

## 附錄：check-context.py

#!/usr/bin/env python3
"""Check a source-bound Skill contract against brand and task snapshots."""
import argparse, hashlib, json, re, math
from urllib.parse import urlparse
from decimal import Decimal
from pathlib import Path
from datetime import datetime, timezone

def json_stringify(value):
    if value is None or isinstance(value,(str,bool)):return json.dumps(value,ensure_ascii=False,separators=(',',':'))
    if isinstance(value,(int,float)):
        if not math.isfinite(value):raise ValueError('CONTEXT_NUMBER_NOT_FINITE')
        if value==0:return '0'
        if 1e-6<=abs(value)<1e21:
            return str(int(value))if int(value)==value else format(Decimal(repr(value)),'f')
        mantissa,exponent=format(float(value),'.16e').split('e')if isinstance(value,int)else repr(value).lower().split('e')
        mantissa=mantissa.rstrip('0').rstrip('.')if '.'in mantissa else mantissa
        return mantissa+'e'+('+'if int(exponent)>=0 else '-')+str(abs(int(exponent)))
    if isinstance(value,list):return '['+','.join(json_stringify(v)for v in value)+']'
    return '{'+','.join(json.dumps(k,ensure_ascii=False)+':'+json_stringify(v)for k,v in value.items())+'}'

def digest(value):
    raw=value if isinstance(value,str) else json_stringify(value)
    return hashlib.sha256(raw.encode()).hexdigest()

def reviewed_evidence_digest(e):
    def stable(v):
        if isinstance(v,list):return [stable(x)for x in v]
        if isinstance(v,dict):return {k:stable(v[k])for k in sorted(v)}
        return v
    return digest(stable(e))

def check(contract, request, context, task=None, now=None):
    now=now or datetime.now(timezone.utc).isoformat().replace('+00:00','Z')
    stage=contract['stages'][request['stage']]
    scope={**(task or {}).get('scope',{}),**request.get('scope',{})}
    if request.get('brand_key'):scope['brand_key']=request['brand_key']
    if task and (task['skill_id']!=contract['skill_id'] or task['stage']!=request['stage'] or any(scope.get(k)!=v for k,v in task['scope'].items())):raise ValueError('TASK_SCOPE_MISMATCH')
    sources={e['id']:e for e in context.get('evidence',[])+(task or {}).get('evidence',[])}
    for e in sources.values():
        m=e.get('social')
        if m:
            kinds={'profile':'profile','post':'text','video_description':'metadata_only','transcript':'transcript','audiovisual_analysis':'audiovisual','comment':'text'}
            if m.get('content_kind')not in kinds or m.get('coverage')!=kinds[m['content_kind']]:raise ValueError('CONTEXT_EVIDENCE_SCHEMA_INVALID')
            if m.get('platform')not in ['facebook','instagram','threads','x','linkedin','youtube']or not all(isinstance(m.get(k),str)and m[k].strip()for k in ['source_id','collection_id','platform_content_id'])or type(m.get('source_revision'))is not int or m['source_revision']<1:raise ValueError('CONTEXT_EVIDENCE_SCHEMA_INVALID')
            if m['content_kind']in ['transcript','audiovisual_analysis']:
                start,end=m.get('start_seconds'),m.get('end_seconds')
                if any(type(v)not in [int,float]or not math.isfinite(v)for v in [start,end])or start<0 or end<=start:raise ValueError('CONTEXT_EVIDENCE_SCHEMA_INVALID')
            if m['content_kind']=='transcript'and(not isinstance(m.get('language'),str)or not m['language'].strip()or m.get('transcript_origin')not in ['manual','automatic','translated']):raise ValueError('CONTEXT_EVIDENCE_SCHEMA_INVALID')
            if m['content_kind']=='audiovisual_analysis':
                a=m.get('analysis',{})
                if not all(isinstance(a.get(k),str)and a[k].strip()for k in ['reader','receipt'])or not isinstance(a.get('modes'),list)or not 1<=len(a['modes'])<=2 or any(v not in ['audio','visual']for v in a['modes']):raise ValueError('CONTEXT_EVIDENCE_SCHEMA_INVALID')
        if digest(e['excerpt'])!=e['content_sha256']:raise ValueError('CONTEXT_EVIDENCE_HASH_MISMATCH')
        if e['source_type']=='website'and re.fullmatch(r'(?:(?:www|m)\.)?(?:facebook\.com|fb\.com|instagram\.com|threads\.(?:com|net)|x\.com|twitter\.com|linkedin\.com|youtube\.com)',urlparse(e['source']).hostname or '')and not e.get('social'):raise ValueError('CONTEXT_SOCIAL_METADATA_REQUIRED')
        if e['source'].split(':')[0].lower() in ['model','assistant','generated','hypothesis']:raise ValueError('CONTEXT_SOURCE_NOT_ORIGINAL')
    for d in context.get('data',[])+(task or {}).get('data',[]):
        linked=[sources.get(e) for e in d['evidence_ids']]
        if not linked or any(e is None for e in linked):raise ValueError('CONTEXT_EVIDENCE_MISSING')
        if any(any(d['scope'].get(k)!=v for k,v in e['scope'].items())for e in linked):raise ValueError('CONTEXT_EVIDENCE_SCOPE_MISMATCH')
        if d['state']=='data_supported' and not any(e['source_type']=='report'for e in linked):raise ValueError('CONTEXT_REPORT_EVIDENCE_REQUIRED')
        conf=d.get('confirmation',{})
        if d['state']=='user_confirmed' and not any(e['source_type'] in ['conversation','approved_document'] and e['source']==conf.get('source') and conf.get('excerpt') and conf['excerpt'] in e['excerpt'] for e in linked):raise ValueError('CONTEXT_CONFIRMATION_EVIDENCE_REQUIRED')
    for item in [context]+([task]if task else []):
        for d in item.get('data',[]):
            ds=d['scope'];v=d['value']
            if ds.get('period_start')and ds.get('period_end')and ds['period_start']>ds['period_end']:raise ValueError('CONTEXT_PERIOD_INVALID')
            if v['type']=='number'and(not math.isfinite(v['number'])or(re.fullmatch('[A-Z]{3}',v['unit'])and v['unit']!=ds.get('currency'))):raise ValueError('CONTEXT_NUMBER_INVALID')
            if d['field']in ['offer.price','rule.target_cpa','task.spend','task.net_revenue','task.non_ad_cost','task.unaccounted_fixed_cost','task.variable_cost','task.fixed_cost']and(v['type']!='number'or not ds.get('currency')or v['unit']!=ds['currency']):raise ValueError('CONTEXT_AMOUNT_INVALID')
    used={}
    def valid_confirmation(e,key):
        return isinstance(e,dict)and e.get('source_type')in ['conversation','approved_document']and not e.get('social')and not re.match(r'^(model|assistant|generated|hypothesis):',e.get('source',''),re.I)and bool(key)and e.get('scope',{}).get('brand_key')==key and bool(e.get('excerpt'))and digest(e['excerpt'])==e.get('content_sha256')
    def social_usable(e):
        m=e.get('social')
        if not m:return True
        a=next((a for a in context.get('source_accounts',[])if a['id']==m['source_id']),None)
        r=next((r for r in context.get('source_reviews',[])if r['id']==m.get('review_id')and r['status']=='approved'),None)
        if not a or a['status']!='confirmed' or a['revision']!=m['source_revision']or not valid_confirmation(a.get('confirmation'),e['scope'].get('brand_key'))or not r or not valid_confirmation(r.get('confirmation'),e['scope'].get('brand_key'))or r['source_revisions'].get(a['id'])!=a['revision']:return False
        return a.get('confirmed_identity_sha256')==digest(dict(platform=a['platform'],identity=a.get('platform_id')or a['url']))and r.get('evidence_sha256',{}).get(e['id'])==reviewed_evidence_digest(e)
    def active(d):
        return d.get('status','active')=='active' and all((not x.get('valid_from') or x['valid_from']<=now)and(not x.get('valid_until')or x['valid_until']>=now)for x in [d]+[sources[i]for i in d['evidence_ids']]) and all(social_usable(sources[i])for i in d['evidence_ids'])
    def evaluate(n):
        if n.get('condition'):
            decision=(task or {}).get('decisions',{}).get(n['condition']['id'])
            if not decision:return [dict(field=n['condition']['id'],reason='branch_decision',location='task')]
            if not decision['applies']:return []
        if 'field' in n:
            if n.get('task_property')=='original_question' and (task or {}).get('original_question','').strip():return []
            pool=context.get('data',[]) if n['location']=='context' else (task or {}).get('data',[]) if n['location']=='task' else context.get('data',[])+(task or {}).get('data',[])
            candidates=[d for d in pool if d['field']==n['field'] and(not n.get('kind')or d['kind']==n['kind'])]
            keys=set(n['scope'])|(set(scope)if n['location']=='task'else set())
            scoped=[d for d in candidates if all(k in scope and d['scope'].get(k)==scope[k]for k in keys)and all(k not in d['scope']or d['scope'][k]==v for k,v in scope.items())]
            valid=[d for d in scoped if active(d)and d['state']in n['states']and d['value']['type']in n['value_types']and(n.get('quantity')!='amount'or(d['value']['type']=='number'and d['value']['unit']==d['scope'].get('currency')))and(n.get('quantity')!='ratio'or(d['value']['type']=='number'and not re.fullmatch('[A-Z]{3}',d['value']['unit'])))and(n.get('quantity')!='count'or(d['value']['type']=='number'and d['value']['number']>=0 and int(d['value']['number'])==d['value']['number']and not re.fullmatch('[A-Z]{3}',d['value']['unit'])))and(not n.get('evidence_roles')or any(sources[i].get('source_role')in n['evidence_roles']for i in d['evidence_ids']))]
            coverage=next((r['minimum_coverage']for r in contract.get('social_evidence',{}).get('field_requirements',[])if r['field']==n['field']),None)
            if coverage:valid=[d for d in valid if not any(sources[i].get('social')for i in d['evidence_ids'])or any((sources[i].get('social',{}).get('coverage')in ['transcript','audiovisual']if coverage=='video_body'else sources[i].get('social',{}).get('coverage')==coverage) for i in d['evidence_ids'])]
            def proofs(d):
                return [p for p in context.get('data',[])+(task or {}).get('data',[])if p['field']=='claim.proof'and p['state']in ['source_stated','user_confirmed','data_supported']and all(k in d['scope']and p['scope'].get(k)==d['scope'][k]for k in ['brand_key','product_id','product_version'])and all(k not in p['scope']or p['scope'][k]==v for k,v in d['scope'].items())and active(p)and any(r['relation']=='proof'and r['target_id']==p['id']for r in d.get('relations',[]))]
            if n.get('requires_proof'):valid=[d for d in valid if proofs(d)]
            usable=list({d['entity_id']:d for d in valid}.values())
            def fail(reason):return [dict(field=n['field'],reason=reason,location=n['location'])]
            if len(usable)<n['min_count']or('exact_count'in n and len(usable)!=n['exact_count']):
                reason='conflicting'if any(d.get('status')=='conflicting'for d in scoped)else'stale_or_unread_evidence'if any(not active(d)for d in scoped)else'unconfirmed'if any(d['state']not in n['states']for d in scoped)else'scope_mismatch'if candidates and not scoped else'missing'
                social=any(sources[i].get('social')for d in scoped for i in d['evidence_ids'])
                if social and any(not active(d)for d in scoped):reason='unconfirmed_social_source'
                elif social and coverage:reason='social_coverage_missing'
                return fail(reason)
            if any(d.get('status')=='conflicting'for d in scoped)or(n['field']in ['brand.identity','rule.target_cpa','rule.target_roas','rule.ranking','rule.adjustment','offer.price']and len({digest(d['value'])for d in valid})>1):return fail('conflicting')
            used.update({d['id']:d for d in usable})
            if n.get('requires_proof'):used.update({p['id']:p for d in usable for p in proofs(d)})
            return []
        if 'any'in n:
            results=[]
            for child in n['any']:
                before=used.copy();result=evaluate(child);selected=used.copy();used.clear();used.update(before)
                if not result:used.update(selected);return []
                results+=result
            return [{**r,'reason':'any_of:'+r['reason']}for r in results]
        return [r for child in n.get('all',[])for r in evaluate(child)]
    missing=evaluate(stage['requires'])
    if contract['skill_id']=='MK-135'and request['stage']=='copy'and not missing:
        proofs={d['id']for d in used.values()if d['field']=='claim.proof'}
        for d in list(used.values()):
            if d['field']=='claim.usp'and not any(x['relation']=='proof'and x['target_id']in proofs for x in d.get('relations',[])):missing.append(dict(field=d['id'],reason='missing_proof_link',location='context'))
    if task and 'expected_task_revision'in request and task['revision']!=request['expected_task_revision']:missing.append(dict(field='task.revision',reason='revision_conflict',location='task'))
    data={d['id']:d for d in context.get('data',[])}
    for old in (task or {}).get('used_context',[]):
        if old['id']not in data or digest(data[old['id']])!=old['sha256']:missing.append(dict(field=old['id'],reason='changed_dependency',location='context'))
    if 'expected_context_revision'in request and request['expected_context_revision']!=context['revision']and not(task or {}).get('used_context'):missing.append(dict(field='context.revision',reason='revision_conflict',location='context'))
    reasons=' '.join(r['reason']for r in missing)
    needs_context=any(r['location']!='task'for r in missing)
    status='conflicting_context'if any(r in reasons for r in ['conflicting','revision_conflict','changed_dependency'])else'needs_decision'if any(r in reasons for r in ['unconfirmed','branch_decision'])else'needs_create'if needs_context and not context['revision']else'needs_context'if needs_context else'needs_task_data'if missing else'ready'
    available=[]
    if status not in ['ready','conflicting_context']:
        for name,candidate in contract['stages'].items():
            if name==request['stage'] or not candidate['delivery']:continue
            before=used.copy();problems=evaluate(candidate['requires']);used.clear();used.update(before)
            if not problems:available.append(dict(stage=name,allowed_output=candidate['allowed_output']))
    return dict(skill_id=contract['skill_id'],stage=request['stage'],status=status,available_stages=available,execution_allowed=status=='ready',delivery_allowed=status=='ready'and stage['delivery'],missing=missing,used_context=[dict(id=d['id'],sha256=digest(d))for d in used.values()if d['id']in data])

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--contract',type=Path,required=True);p.add_argument('--snapshot',type=Path,required=True);p.add_argument('--method',type=Path,required=True);p.add_argument('--purpose',choices=['start','delivery'],default='delivery');a=p.parse_args()
    c=json.loads(a.contract.read_text());snapshot=json.loads(a.snapshot.read_text())
    if hashlib.sha256(a.method.read_bytes()).hexdigest()!=c.get('method_sha256',c['source_sha256']):raise ValueError('CONTEXT_SKILL_VERSION_MISMATCH')
    result=check(c,snapshot['input'],snapshot['context'],snapshot.get('task'),snapshot.get('now'))
    print(json.dumps(result,ensure_ascii=False,indent=2));raise SystemExit(0 if result['delivery_allowed'if a.purpose=='delivery'else'execution_allowed']else 1)
