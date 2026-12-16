# AGENTS.md（pe-aio リポジトリ運用ルール）

作業開始前に、必ずこのファイルと `spec/` 台帳（`spec/registry/spec-registry.yml`、`spec/registry/distribution-registry.yml`）を確認すること。

## 役割分担（X軸／Y軸）

- `index.md`（公開URL: `index.html`、ゲートウェイ）はSSOT。最上位定義「PE-AIOとは」を保持し、`showcase.html`（X軸）と `spec/`（Y軸）への導線を持つ。
- `showcase.md`（公開URL: `showcase.html`）はX軸（IGO：インフォメーションゲイン最適化）領域。自然言語による試行錯誤・実測ログを、既存CMS構造（`_posts/`）と動的タグ絞り込みで柔軟に管理する。TAOシリーズ（親1＋衛星5）および仕様データは `showcase.html` に一切登録しない。
- `spec/` はY軸（TAO：トピックオーソリティ最適化）領域。体系化・構造化・境界線定義を担い、TAOシリーズと仕様データのすべてを `spec/` 配下の台帳のみで一元管理する。

- `igo.md`（公開URL: `igo.html`）はIGO（Information Gain Optimization）の定義ページ。確定版本文・Mermaid図・見出し構造は書き換えず、強調記号を追加しない。

- `tao.md`（公開URL: `tao.html`）はTAO（Topic Authority Optimization）の定義ページ。確定版本文・Mermaid図・見出し構造は書き換えず、強調記号を追加しない。

## spec/ フォルダ構成

```text
spec/
  index.md                        # エントリポイント（公開URL: /pe-aio/spec/）
  specs/<document_id>.yaml        # YAMLコンテナ（SSOTデータ）
  specs/<document_id>.html        # ビルド生成View（手で編集しない）
  templates/spec-template.yaml    # コンテナ＆カプセル・スキーマテンプレート
  registry/spec-registry.yml      # Spec台帳
  registry/distribution-registry.yml  # 記事・配信台帳（TAOシリーズ）
  scripts/build_spec.py           # 検証＋View生成ビルド
```

## ビルド手順

1. YAMLコンテナを `spec/specs/` に配置する（`metadata` ＋ `Pxx-Cxx-Sxx-Bxx` カプセル、TOML／DOT／Mermaid／Markdown格納）。
2. リポジトリルートで `python3 spec/scripts/build_spec.py` を実行する。YAML構文・metadata必須キー・カプセルID・埋め込みTOMLを検証し、同名View HTMLを生成する。生成HTML内のリンクは相対パスのみ（`/pe-aio/spec/` 配下でリンク切れを起こさない）。
3. 生成されたHTMLもコミットする（GitHub Pagesのブランチ配信でそのまま公開されるため）。
4. 台帳2件を更新する。未公開媒体のURLスロットは空文字 `""` のままにし、推測でダミーURLを入れない。

## 台帳更新ルール

- Spec台帳: Spec ID、`document_id`、ファイルパス、HTML／YAML／RAWの各URL、`version`、`status`（`DRAFT`／`LOCKED` 等）、継承元SSOT、更新日を記録する。
- 記事・配信台帳: 記事ID、役割（親／衛星）、SSOTスピンアウト元、ターゲットキーワード軸（日／英）、親記事参照（純粋ハブ＆スポーク、衛星同士の横リンク禁止）、各媒体URLスロット、ステータスを記録する。
- 公開済みの情報だけをJSON-LD・台帳・本文に書く。未公開記事のURLや内容を先走って記述しない。

## 接続ポイント

- ゲートウェイ `index.md` のカード群から `spec/`（TAO）へリンクカード1本を張り、孤立させない。
- `spec/index.md` からゲートウェイ（`../`）とショーケース（`../showcase.html`）へ戻りリンクを張る。

## en/（英語版）

- `en/index.html` は英語統合SSOT（Chapter 1〜4統合）。ヘッダーのリンクは `showcase.html` と `https://atsutaeito.github.io/protocol-engineering-spec/` のみ。
- `en/showcase.html` は英語ショーケース。今後の Medium・Speaker Deck 投稿の追加は `en/posts.json`（上が最新・降順）のみを更新する。
- `en/` は日本の記事進行や `spec/` 台帳とは完全に独立して扱う。
