---
layout: default
title: "IGOとは | Information Gain Optimization - PE-AIO"
description: "IGO（Information Gain Optimization）とは、自分の考え方や経験知の情報価値を、AIや読者に正しく判断してもらえる形に言語化し、足りなければ探求して価値そのものを高めていく考え方です。"
---

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "WebPage",
      "@id": "https://atsutaeito.github.io/pe-aio/igo.html#webpage",
      "url": "https://atsutaeito.github.io/pe-aio/igo.html",
      "name": "IGOとは | Information Gain Optimization - PE-AIO",
      "inLanguage": "ja",
      "isPartOf": {
        "@id": "https://atsutaeito.github.io/pe-aio/#website"
      },
      "author": {
        "@id": "https://atsutaeito.github.io/pe-aio/#person"
      },
      "mainEntity": {
        "@id": "https://atsutaeito.github.io/pe-aio/#term-igo"
      }
    },
    {
      "@type": "DefinedTerm",
      "@id": "https://atsutaeito.github.io/pe-aio/#term-igo",
      "name": "IGO（Information Gain Optimization）",
      "description": "自分の考え方や経験知の情報価値を、AIや読者に正しく判断してもらえる形に言語化し、足りなければ探求して価値そのものを高めていく考え方。情報差分（独自性）は無理に追うものではなく、その結果として現れる。提唱者が実践している作業仮説であり、確立した理論ではない。",
      "inDefinedTermSet": {
        "@id": "https://atsutaeito.github.io/pe-aio/#terms"
      }
    },
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        {
          "@type": "ListItem",
          "position": 1,
          "name": "PE-AIO ゲートウェイ",
          "item": "https://atsutaeito.github.io/pe-aio/"
        },
        {
          "@type": "ListItem",
          "position": 2,
          "name": "IGOとは",
          "item": "https://atsutaeito.github.io/pe-aio/igo.html"
        }
      ]
    }
  ]
}
</script>

# IGOとは：プロトコルエンジニアリングとPE-AIOの世界観による整理

IGO（Information Gain Optimization）とは、自分の考え方や経験知の情報価値を、AIや読者に正しく判断してもらえる形に言語化し、足りなければ探求して価値そのものを高めていく考え方です。情報差分（独自性）は無理に追うものではなく、その結果として現れるものです。

```mermaid
flowchart TB
  PE["プロトコルエンジニアリング<br>（出発点：知的主権を保ちAIと対話）"] --> EX1

  subgraph IGO["IGO（Information Gain Optimization）：言語化と探求で情報価値を高めるサイクル"]
    direction TB
    EX1["1st EX：Exploration<br>考え方や経験知をSSOTとして言語化・構造化"] --> EVAL["IGOの確認（Decision 1の4象限・X軸参考値）<br>情報価値を操作せず現在地を観測"]
    EVAL -->|価値が低い・探求不足| EXPLORE["IGOを高める探求<br>1st EXへ戻り新しい発見・実践を加えて中身を高める"]
    EXPLORE --> EX1
    EVAL -->|独自性あり・構造形成あり| STAR["★ 主星：SSOT<br>（LLMOの中核＝情報価値を持つ一次情報）"]
  end

  EVAL -->|認知降伏・一般化の引力| BUZZ["× 漂白Buzz<br>（既存情報と区別がつかない状態）"]
  EVAL -->|ナレッジグラフ未形成| SEED["▲ 主星の種<br>（判断データは薄いが構造が未整理）"]

  STAR --> EX2["2nd EX：Exploitation<br>LLMO for AI ＋ LLMO for Human へ分光"]
  EX2 --> TAO["TAO（Y軸・恒星系）と接続<br>衛星群と結びつき知性空間として機能"]
  TAO --> EX3["3rd EX：Exchange<br>フロー空間の話題を知性空間へ導く"]
```

## 1. 出発点はプロトコルエンジニアリングにある

IGOの出発点は、検索対策や話題づくり（Buzz）ではなく、プロトコルエンジニアリングそのものにあります。自分の持つ考え方や経験知を言語化したい、その知性の削り出しにAIの力を借りたい、というのが原点です。

人間（有機的思考）とAI（直線的思考）の間には構造的断絶があるため、知的主権をAIへ渡して丸投げする（認知降伏）と、AI特有の「一般化の引力」によって無難な一般論（漂白Buzz）に寄りやすくなります。そこで、知的主権を手放さずにAIと対話を重ねながら、自分の考えや経験知をSSOTとして言語化していきます（1st EX / Exploration）。こうして自分の思考を削り出していった結果が、Googleの特許などで語られるインフォメーションゲイン（情報価値）の考え方と自然に重なった、というのが実際の順序です。

## 2. 情報価値の操作ではなく正しい言語化

そのため、IGOが目指すのは、見かけの表現を工夫して情報価値の高さを操作することではありません。自分が持っている考え方や経験知の価値をAIや読者に正しく判断してもらうために、曖昧さを減らして言語化・構造化し、発信していくことです。最適化の対象は言い回しではなく、言語化の正確さと中身の価値そのものです。

## 3. 4象限での見方と探求のサイクル

提唱者が使っている自作診断（Decision 1の4象限・X軸の参考値）の考え方でも、AIの知識ベースに判断データが極めて薄い領域では、文章の内部で概念同士の結びつき（ナレッジグラフ）が形成できていなければ「▲主星の種」に留まります。判断データがある既存領域では、既存の情報に対して差別化ができていなければ「×漂白Buzz」に分類されます。もし評価の結果として情報価値が低いと分かった場合も、言い回しを操作して数値を上げようとするのではなく、1st EX（Exploration）に戻って自分自身で探求し、新しい発見や実践を加えて中身そのものの価値を高めていきます。

## 4. LLMOの中核（1st EX）とTAOとのつながり

PE-AIOのコアは LLMO ＋ Delivery であり、そのLLMOの中核になるのが1st EXで削り出したSSOT（★主星）です。SSOTの情報価値（IGO）が弱ければ、2nd EX（LLMO for AI と LLMO for Human への分光・恒星系化）や3rd EX（フロー放流）をどれだけ頑張っても限界があります。逆に、1st EXで削り出した★主星を、2nd EXの衛星群による知性体系（TAO）と結びつけて知性空間として配置することで、全体が一つの仕組みとして働くようになります。

自分の考え方や経験知を言語化し、価値を正しく届けるために構造化し、足りなければ探求して新しい発見を加えていく。その一連のサイクルが、PE-AIOにおけるIGOの基本的な考え方です（※なお、本整理は提唱者が実践している作業仮説であり、確立した理論や計算式の開示・効果保証を意図するものではありません）。

## 5. 関連ページ

- [PE-AIO 公式ゲートウェイ（SSOT）](https://atsutaeito.github.io/pe-aio/)
- [PE-AIO ショーケース（X軸の試行錯誤記録）](https://atsutaeito.github.io/pe-aio/showcase.html)
- [PE-AIO 用語集（glossary.toml）](https://atsutaeito.github.io/pe-aio/glossary.toml)
- [プロトコルエンジニアリングとは（about_ja）](https://atsutaeito.github.io/protocol-engineering/about_ja.html)
