<p align="center">
  <a href="README.md"><img alt="English" src="https://img.shields.io/badge/English-555555?style=for-the-badge"></a>
  <a href="README.ja.md"><img alt="日本語" src="https://img.shields.io/badge/%E6%97%A5%E6%9C%AC%E8%AA%9E-1F6F5C?style=for-the-badge"></a>
  <a href="README.th.md"><img alt="ภาษาไทย" src="https://img.shields.io/badge/%E0%B8%A0%E0%B8%B2%E0%B8%A9%E0%B8%B2%E0%B9%84%E0%B8%97%E0%B8%A2-555555?style=for-the-badge"></a>
</p>

# Universal UX/UI Design

**UI/UX とフロントエンドのデザイン・リデザイン・レビューを行うエージェント用スキル。「AI が作った感じ」ではなく、意図を持って人がデザインしたような仕上がりを目指します。**

Claude(アプリ / Claude Code)、OpenAI Codex、Google Antigravity(`agy`)、Gemini CLI、Cursor など、`SKILL.md` や `AGENTS.md` を読むエージェントで動作します。標準フォントは **Kanit**(タイ語・見出し)と **Montserrat**(欧文・UI・数字)です。

![tests](https://img.shields.io/badge/tests-315%20passing-1F6F5C) ![agents](https://img.shields.io/badge/agents-Claude%20%C2%B7%20Codex%20%C2%B7%20Antigravity%20%C2%B7%20Gemini%20%C2%B7%20Cursor-555555) ![license](https://img.shields.io/badge/license-MIT-1F6F5C)

---

## できること

- **新規デザイン**:プロダクトを理解 → 方向性を 5 案出して、ありがちな案を外す → デザインシステムを作る → コンポーネントとレイアウトを設計。
- **リデザイン**:既存サイトのデザインを抽出 → 「AI っぽさ」を採点 → リデザイン → 前後のスコアを比較。
- **好きなサイトから学ぶ**:リンクを渡す → ムードボードを作成 → 自分だけの配色に変換(コピーはしません)。
- **プロのサイトから学ぶ**:**144 のプロフェッショナルなサイト**から学習済み(`references/learned/`)。1,000 サイト以上に拡張可能。文字サイズの比率、行間、角丸、色の実測中央値をカテゴリ別にまとめています。
- **20 のシグネチャーインタラクション**:3D チルト、数字のポップイン、テキストの状態切り替え、紙吹雪、Gooey なプラス展開、アイコン切り替え、成功チェック、アバターグループのホバー、カードスタックのホバー、エラー時のシェイク、入力クリア時のディゾルブ、スケルトンからの表示、テキストリビール、シマーテキスト、オーガニックシマー、ドロップダウンのモーフ、トーストの開閉、いいねボタン、「詳しく見る」ホバー、チェックボックス。CSS/JS 版と React 版、デモとテスト付き。
- **細かいマイクロインタラクション**:トークン、時間とイージングを明記した 50 種のカタログ、すぐ使える CSS/JS ライブラリ、React + Motion のプリセットと実装例、アニメーションアイコン、モーション用プロンプト、モーション専用リンターを含む一式。
- **レビュー**:AI っぽさスコア 0〜100、WCAG コントラスト、4 つの画面幅でのスクリーンショット、タイ語の文字切れ検出、axe-core によるアクセシビリティ診断。

## インストール

オープンな Agent Skills 形式(`SKILL.md`)なので、1 つのフォルダですべてのエージェントに対応します。

**マシン上のすべてのエージェントに一括インストール(推奨)**
```bash
git clone https://github.com/Aishi-Lab/universal-ux-ui-design ~/.universal-ux-ui-design
~/.universal-ux-ui-design/install.sh
```
Windows:`powershell -ExecutionPolicy Bypass -File install.ps1`

インストーラーがどのエージェントが入っているかを調べ、それぞれにスキルをリンクします。全エージェントが同じコピーを共有するので、`git -C ~/.universal-ux-ui-design pull` だけで全部が更新されます。

**プロジェクトに追加**(チームで使う場合や、スキル未対応のエージェント向け):
```bash
~/.universal-ux-ui-design/install.sh --project ./my-app
```
スキルを `.agents/skills/` と `.claude/skills/` に置き、`AGENTS.md`、`GEMINI.md`、`CLAUDE.md`、`.cursor/rules/`、`.github/copilot-instructions.md`、`.windsurf/rules/` にルールを追加します。その他のオプション:`--copy`(リンクではなくコピー)、`--uninstall`。

| エージェント | グローバルの場所 | 呼び出し方 |
|---|---|---|
| Claude Code | `~/.claude/skills/` | 自動、または `/universal-ux-ui-design` |
| Claude アプリ | Customize → Skills で .zip をアップロード | 自動 |
| OpenAI Codex(CLI / IDE / アプリ) | `~/.codex/skills/`、`~/.agents/skills/` | 自動、または `$universal-ux-ui-design` |
| Google Antigravity / `agy`(App, IDE, CLI) | `~/.gemini/config/skills/` | 自動、または `/universal-ux-ui-design` |
| Gemini CLI | `~/.gemini/skills/` | 自動 |
| Cursor | `~/.cursor/skills/` + `.cursor/rules/` | 自動 |
| GitHub Copilot、Windsurf、Zed、Jules など `AGENTS.md` を読むもの | `--project` を使用 | ルールファイルから読み込み |

または:`npx skills add Aishi-Lab/universal-ux-ui-design -g`(`-g` でグローバルに入ります。付けないと一時的なセッションフォルダに入ります)。

**スクリプト用**
```bash
# 必須:Python 3(標準ライブラリのみ)
# スクリーンショット / ムードボード / visual QA:
pip install playwright && playwright install chromium
# アクセシビリティ診断(任意。無ければ CDN から読み込み):
npm i -g axe-core
```

## 使い方

エージェントに話しかけるだけです。例:

- `Universal UX/UI Design でコーヒーショップのランディングページをデザインして`
- `このサイトを AI っぽく見えないようにリデザインして:https://example.com`
- `このページのボタンとフォームにマイクロインタラクションを追加して`
- `Motion でトーストと、ドラッグで閉じられるボトムシートを作って`
- `この 3 サイトからムードボードを作って、うちの配色を作って`
- `このページの UX とアクセシビリティの問題をチェックして`

## ツール(`scripts/`)

| スクリプト | 内容 |
|---|---|
| `extract_design.py` | URL → 色、フォント、サイズ、角丸、影、余白、ブレークポイント、CSS 変数、ページ構造を DESIGN.md / JSON に出力。スクリーンショット付き |
| `moodboard.py` | 複数の URL → 配色・フォント・デスクトップ/モバイルのスクリーンショットを並べたムードボード |
| `remix_design.py` | 参考サイトを自分の配色に変換:アクセントの色相をずらし、AI っぽい紫を避け、ニュートラルを調整し、Kanit/Montserrat に置き換え |
| `make_tokens.py` | プロダクト種別(12)+ スタイル(9)→ `tokens.css`、`tailwind.config.js`、WordPress `theme.json`、`tokens.json` |
| `contrast_matrix.py` | すべての色の組み合わせの WCAG コントラストと修正案。HTML 表も出力 |
| `anti_slop_check.py` | HTML/CSS/JSX から AI っぽいパターン(紫グラデーション、Inter、グラスモーフィズム、絵文字アイコン、英語とタイ語の誇大コピーなど)を検出し 0〜100 で採点 |
| `compare_designs.py` | 前後比較レポート:直ったもの、残っているもの、新しく入ったもの |
| `visual_qa.py` | 360/768/1280/1920 でスクリーンショット。はみ出し、タイ語の文字切れ、詰まったタイ語の行間、小さすぎるタップ領域、alt/ラベル漏れ、axe-core 診断 |
| `learn_from_sites.py` | 多数のプロのサイトから学習(`references/pro-sites.txt` に 179 サイト、1,000 以上に拡張可)。AI っぽいサイトは除外、中断しても再開可能 |
| `motion_lint.py` | CSS/JSX/TSX/Vue/Svelte のモーションを検査:`transition: all`、`scale(0)`、登場時の ease-in、300 ms 超、レイアウトプロパティのアニメーション、reduced motion 未対応、タッチ未考慮の hover、無限ループ。エラー時は終了コード 1(CI 向け) |
| `design_data.py` | 他のスクリプトが使う配色・スタイル・色計算の共通データ |

### 組み合わせ例

```bash
cd scripts

# 1) 好きなサイトを見る
python3 moodboard.py https://site-a.com https://site-b.com -o moodboard

# 2) 自分の配色にしてトークンを生成
python3 remix_design.py moodboard/01.json -o remix.json
python3 make_tokens.py --from-json remix.json -o tokens
python3 contrast_matrix.py --tokens tokens/tokens.json --html contrast.html

# またはプロダクト種別 + スタイルから始める
python3 make_tokens.py --list
python3 make_tokens.py --product saas --style swiss -o tokens

# プロのサイトから学習(インターネット必須、1 サイト約 1〜3 秒)
python3 learn_from_sites.py ../references/pro-sites.txt -o ../references/learned -j 8

# マイクロインタラクション:assets/motion/demo.html を開くと全種類を試せます
python3 motion_lint.py ../my-site/src

# 3) レビュー
python3 anti_slop_check.py ../my-site/
python3 visual_qa.py https://my-site.com -o qa
python3 compare_designs.py old-site/ new-site/ --md compare.md
```

## マイクロインタラクション(`assets/motion/`)

| ファイル | 用途 |
|---|---|
| `motion.css` | トークン(イージング、時間、距離)+ すぐ使えるクラス:ボタンの押下、ローディングボタン、フォーカス、リンク下線、入力欄、チェックボックス、スイッチ、ラジオ、タブ、ツールチップ、ドロップダウン、モーダル、シート、トースト、スタッガー、カード、アコーディオン、いいね、スケルトン、スピナー、プログレス、スクロール表示、View Transitions。すべて reduced motion 対応 |
| `motion.js` | 依存なしのヘルパー:`MI.tabs`、`MI.toast`、`MI.reveal`、`MI.flip`、`MI.countUp`、`MI.copy`、`MI.shake`、`MI.busy`、`MI.navigate` |
| `react/presets.ts` | `motion/react` 用のイージング、時間、スプリング、バリアント |
| `react/AnimatedIcon.tsx` | アニメーションアイコンのテンプレート(ベル、矢印、チェック) |
| `react/examples.tsx` | ボタン、`layoutId` のタブ、ドロップダウン、モーダル、ドラッグで閉じるボトムシート、トーストスタック、並べ替えできるリスト |
| `demo.html` | 全インタラクションをクリックして試せるページ |
| `signature.css` + `signature.js` | 20 のシグネチャーインタラクション(`MI.sig.*`) |
| `react/signature.tsx` | React 版:`TiltCard`、`NumberPop`、`TextSwap`、`IconSwap`、`SuccessCheck`、`TextReveal`、`MorphMenu`、`LikeButton` |
| `signature-demo.html` | 20 種すべてを番号付きでブラウザで試せるページ |

ルールは `references/micro-interactions.md` にあります:使用頻度による判定(高頻度やキーボード操作はアニメーションなし)、目的の明確化、最も軽い手段の選択、トークン、アクセシビリティ、レビュー用チェックリスト。

## 20 のシグネチャーインタラクション

`assets/motion/signature-demo.html` を開くと試せます。仕様、使いどころ、日常のプロダクト UI で安全に使えるものは `references/micro-interactions.md` §3b にあります。

| # | インタラクション | # | インタラクション |
|---|---|---|---|
| 1 | 3D チルト | 11 | 入力クリア時のディゾルブ |
| 2 | 数字のポップイン | 12 | スケルトンからの表示 |
| 3 | テキストの状態切り替え | 13 | テキストリビール |
| 4 | 紙吹雪 | 14 | シマーテキスト |
| 5 | Gooey なプラス展開 | 15 | オーガニックシマー |
| 6 | アイコン切り替え | 16 | ドロップダウンのモーフ |
| 7 | 成功チェック | 17 | トーストの開閉 |
| 8 | アバターグループのホバー | 18 | いいねボタン |
| 9 | カードスタックのホバー | 19 | 「詳しく見る」ホバー |
| 10 | エラー時のシェイク | 20 | チェックボックス |

```html
<link rel="stylesheet" href="assets/motion/motion.css">
<link rel="stylesheet" href="assets/motion/signature.css">
<script src="assets/motion/motion.js"></script>
<script src="assets/motion/signature.js"></script>
<script>
  MI.sig.number(document.querySelector('#total'), 12899);    // 数字のポップイン
  MI.sig.swap(document.querySelector('#save-label'), '保存しました'); // テキスト切り替え
  MI.sig.morph(document.querySelector('.mi-morph'));           // ドロップダウンのモーフ
</script>
```

## リファレンス(`references/`)

| ファイル | 内容 |
|---|---|
| `typography.md` | Kanit + Montserrat の役割、文字サイズの比率、タイ語の行間、そのまま使える CSS |
| `palettes.md` | プロダクト種別ごとの 12 配色、ダークモード、避けるべき色 |
| `styles.md` | 9 つの方向性(Swiss、Editorial、Brutalist、Organic、Retro-tech、Luxury、Playful、Industrial、タイ文化)とトークン |
| `ui-components.md` | コンポーネント仕様(ボタン、フォーム、ナビ、カード、テーブル、モーダルなど)と 9 種のページレイアウト |
| `ux-checklist.md` | UX と WCAG 2.2 AA のチェックリスト |
| `micro-interactions.md` | モーションの体系:判定、トークン(イージング、時間、スプリング)、仕様付き 50 種カタログ、アクセシビリティ、パフォーマンス、チェックリスト |
| `animated-icons.md` | アイコンのルールと動きの語彙(Its Hover の考え方) |
| `motion-prompts.md` | 1 つのマイクロインタラクション用と、短いモーショングラフィックス動画用のプロンプトテンプレート |
| `pro-sites.txt` | 学習対象のプロのサイト。13 カテゴリ(`URL | カテゴリ`) |
| `learned/` | 学習結果(`learn_from_sites.py` が出力) |

## 144 のプロのサイトから分かったこと

- 本文は 16 px、欧文本文の行間は約 1.5
- 角丸はほとんどが 4〜8 px
- 本文のコントラストは非常に高い(中央値で約 17:1)
- アクセントカラーは青が最多(44%)、紫は少数
- よく使われるブレークポイント:640 / 768 / 1024 / 1280 px

カテゴリ別の詳細:[`references/learned/learned-patterns.md`](references/learned/learned-patterns.md)

## テスト

スキル内のすべてのコンポーネントに自動テストがあります。まとめて実行:

```bash
bash tests/run_all.sh
```

| テスト | 件数 | 対象 |
|---|---|---|
| `tests/test_scripts.sh` | 40 | すべての Python ツール(フィクスチャ使用)、`install.sh`(グローバル、プロジェクト、`--copy`、アンインストールを隔離した HOME で検証)、連携ファイル、`SKILL.md` のフロントマター、ドキュメントが参照する全ファイル |
| `tests/test_motion_components.py` | 91 | CSS/JS の各マイクロインタラクションを Chromium で実際に操作(状態、計算済みスタイル、タイミング)。通常と reduced motion の 2 回実行、モバイルのはみ出しも確認 |
| `tests/test_signature_components.py` | 112 | 20 のシグネチャーインタラクションを Chromium で操作。通常と reduced motion(動きは止め、状態変化は維持)、タッチ環境も確認 |
| `tests/test_react_components.py` | 72 | TypeScript の strict チェック、esbuild バンドル後、React + Motion の全コンポーネント(シグネチャー含む)を Chromium で描画・操作。通常と reduced motion |

React のテストは初回実行時に `tests/react/` に開発用依存をインストールします(Node 18 以上)。

## 構成

```
universal-ux-ui-design/
├── SKILL.md                  # エージェントが従うワークフロー
├── assets/motion/            # マイクロインタラクションのライブラリ(CSS、JS、React)
├── integrations/             # AGENTS.md、GEMINI.md、Cursor、Windsurf、Copilot 用ルール
├── LICENSE · THIRD_PARTY_NOTICES.md
├── install.sh / install.ps1  # 全エージェントへのインストール
├── references/               # デザインのリファレンス
├── scripts/                  # Python ツール 11 本
└── tests/                    # 全コンポーネントの自動テスト
```

## 原則

- 参考サイトからは学ぶが、ロゴ・ブランド名・画像・文章は**コピーしない**。
- 文字色の組み合わせはすべて WCAG AA(4.5:1)を満たす。
- タイ語は読みやすく:行間 1.7〜1.8、字間を詰めない、両端揃えにしない。
- モーションには目的が必要。頻繁な操作やキーボード操作は即時に反応させる。

## 注意

- ボットをブロックするサイトや、すべてを JavaScript で描画するサイトは抽出が不完全になることがあります。`--screenshot` を使うか、ページを HTML で保存してファイルを渡してください。
- axe-core が見つけられるのはアクセシビリティ問題のおよそ 3 分の 1 です。`ux-checklist.md` で目視の確認も行ってください。

## ライセンス

[MIT](LICENSE) © 2026 Maythasit (Aishi-Lab)。著作権表示とライセンス文を残せば、商用を含めて自由に使用・改変・再配布できます。

参考にしたプロジェクトとその元ライセンス、フォントと依存パッケージのライセンスは [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) にまとめています。`references/learned/` に含まれるのは計測値(サイズ、色、ブレークポイント)だけで、サイトのコンテンツは含みません。

## クレジット

コードや文章を直接コピーしたものはありません。以下から考え方を学び、書き直しています:
- [anthropics/skills — frontend-design](https://github.com/anthropics/skills)
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)(MIT)
- [vercel-labs/agent-skills — web-design-guidelines](https://github.com/vercel-labs/agent-skills)
- [emilkowalski/skill](https://github.com/emilkowalski/skill) — アニメーションの原則(MIT)
- [lottiefiles/motion-design-skill](https://github.com/lottiefiles/motion-design-skill)(MIT)
- [ibelick/ui-skills](https://github.com/ibelick/ui-skills)(MIT)
- [Its Hover](https://itshover.com) — アニメーションアイコンの考え方(Apache-2.0)
- [Prompt Motion](https://www.prompt-motion.com) — モーション動画のブリーフ構成(プロンプトは各作者に帰属)
