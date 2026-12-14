---
layout: spec
title: PE-AIO Spec（TAO）
description: PE-AIO Y軸（TAO：トピックオーソリティ最適化）の仕様台帳とYAMLコンテナ。知性空間の体系化・境界線定義を担う領域。
permalink: /spec/
---

# PE-AIO Spec（TAO）

PE-AIOのY軸（TAO：Topic Authority Optimization／トピックオーソリティ最適化）を担う仕様領域です。体系化・構造化・境界線定義を行い、TAOシリーズと仕様データはこの `spec/` 配下の台帳で一元管理します。自然言語による試行錯誤・実測ログ（X軸：IGO）は[ショーケース](../showcase.html)側で管理し、ここには混在させません。

- SSOT（ゲートウェイ）: [PE-AIOゲートウェイ](../)
- X軸（IGO）: [PE-AIOショーケース](../showcase.html)

## 仕様台帳（Spec Registry）

| Spec ID | Title | Version | Status | View (HTML) | Spec (YAML) | Raw |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| pe-aio-tao-hub | PE-AIO TAO Architecture: Boundary &amp; Hub-and-Spoke Specification | 1.0.0 | DRAFT | [View HTML](specs/pe-aio-tao-hub.html) | [YAML](specs/pe-aio-tao-hub.yaml) | [RAW](https://raw.githubusercontent.com/AtsutaEito/pe-aio/main/spec/specs/pe-aio-tao-hub.yaml) |

台帳ファイル: [spec-registry.yml](registry/spec-registry.yml) / [distribution-registry.yml](registry/distribution-registry.yml)

## 記事・配信台帳（TAOシリーズ：親1本＋衛星5本）

衛星同士の横リンクは作らない純粋ハブ＆スポーク構成です。未公開媒体のURLは台帳上で空欄のまま管理します。

| Article ID | 役割 | テーマ | Status |
| :--- | :--- | :--- | :--- |
| tao-parent | 親 | PE-AIO TAO親記事：AIO・LLMO・GEO・AEOの全体地図 | YAML_PUBLISHED |
| tao-sat-01 | 衛星 | GEO・AEOとPE-AIOの境界線 | PLANNED |
| tao-sat-02 | 衛星 | LLMOとPE-AIOの境界線 | PLANNED |
| tao-sat-03 | 衛星 | 進化したSEOと空白ワード戦略 | PLANNED |
| tao-sat-04 | 衛星 | トピッククラスターと恒星系（TAO）の境界線 | PLANNED |
| tao-sat-05 | 衛星 | 精神論AIOと実測するPE-AIOの境界線 | PLANNED |

## コンテナ＆カプセル方式

各仕様はYAMLコンテナ1本に、`metadata` と `Pxx-Cxx-Sxx-Bxx` 単位のカプセル（TOML／DOT／Mermaid／Markdown）を格納します。YAMLを `spec/specs/` に配置し、ビルドスクリプトを実行するとView（HTML）が生成され、Spec（YAML）・RAWへの参照導線が揃います。

- テンプレート: [spec-template.yaml](templates/spec-template.yaml)
- ビルド: `python3 spec/scripts/build_spec.py`
