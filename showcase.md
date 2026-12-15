---
layout: showcase
title: PE-AIO Showcase | 関連記事
description: PE-AIO関連記事のショーケース。記事から積み上げて読む。
permalink: /showcase.html
---
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "CollectionPage",
      "@id": "https://atsutaeito.github.io/pe-aio/showcase.html#collection",
      "url": "https://atsutaeito.github.io/pe-aio/showcase.html",
      "name": "PE-AIO Showcase | 関連記事",
      "description": "PE-AIO関連記事のショーケース。記事から積み上げて読む。",
      "inLanguage": "ja",
      "isPartOf": { "@id": "https://atsutaeito.github.io/pe-aio/#website" },
      "author": { "@id": "https://atsutaeito.github.io/pe-aio/#person" },
      "mainEntity": { "@id": "https://atsutaeito.github.io/pe-aio/showcase.html#itemlist" }
    },
    {
      "@type": "ItemList",
      "@id": "https://atsutaeito.github.io/pe-aio/showcase.html#itemlist",
      "itemListOrder": "https://schema.org/ItemListOrderAscending",
      "numberOfItems": {{ site.posts | size }},
      "itemListElement": [
        {% for post in site.posts %}
        {
          "@type": "ListItem",
          "position": {{ forloop.index }},
          "url": "https://atsutaeito.github.io{{ post.url | relative_url }}",
          "name": {{ post.title | jsonify }}
        }{% unless forloop.last %},{% endunless %}
        {% endfor %}
      ]
    },
    {
      "@type": "BreadcrumbList",
      "@id": "https://atsutaeito.github.io/pe-aio/showcase.html#breadcrumb",
      "itemListElement": [
        { "@type": "ListItem", "position": 1, "name": "PE-AIOゲートウェイ", "item": "https://atsutaeito.github.io/pe-aio/" },
        { "@type": "ListItem", "position": 2, "name": "PE-AIO Showcase", "item": "https://atsutaeito.github.io/pe-aio/showcase.html" }
      ]
    }
  ]
}
</script>
<div class="site"><a href="{{ '/' | relative_url }}">PE-AIO Showcase | 関連記事</a></div>
<div class="label">プロトコルエンジニアリング</div>
<h1>PE-AIO Showcase</h1>
<div class="sns">
<a href="https://x.com/3wip_eito" target="_blank" rel="noopener" aria-label="X"><svg width="20" height="20" viewBox="0 0 24 24" fill="#fff"><path d="M18.9 2H22l-6.8 7.8L23.2 22h-6.3l-4.9-6.4L6.4 22H3.3l7.3-8.3L2.8 2h6.4l4.4 5.9L18.9 2zm-1.1 18h1.7L7.1 3.9H5.3L17.8 20z"/></svg></a>
<a href="https://www.instagram.com/3wip_eito" target="_blank" rel="noopener" aria-label="Instagram"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="#fff"/></svg></a>
<a href="https://www.threads.com/@3wip_eito" target="_blank" rel="noopener" aria-label="Threads"><svg width="20" height="20" viewBox="0 0 24 24" fill="#fff"><path d="M12 2a10 10 0 1 0 10 10h-2.2A7.8 7.8 0 1 1 12 4.2c2.4 0 4.5 1.1 5.9 2.9l1.7-1.4A10 10 0 0 0 12 2zm4.6 9.1c-.4-1.9-2-3.1-4.1-3.1-2.6 0-4.5 2-4.5 4.6s1.9 4.6 4.5 4.6c1.9 0 3.4-1 4-2.6h-3.9v-1.9h6.1c.1.4.1.8.1 1.2 0 3.2-2.7 5.5-6.3 5.5C8.7 19.4 5.8 16.5 5.8 12.6S8.7 5.8 12.5 5.8c2.9 0 5.2 1.7 6 4.2l-1.9 1.1z"/></svg></a>
<a href="https://www.youtube.com/@eito.atsuta" target="_blank" rel="noopener" aria-label="YouTube"><svg width="22" height="22" viewBox="0 0 24 24" fill="#fff"><path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.5 12 4.5 12 4.5s-7 0-8.9.6A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12 31 31 0 0 0 1 16.8a3 3 0 0 0 2.1 2.1c1.9.6 8.9.6 8.9.6s7 0 8.9-.6a3 3 0 0 0 2.1-2.1A31 31 0 0 0 23.5 12 31 31 0 0 0 23 7.2zM9.8 15.5v-7l6 3.5-6 3.5z"/></svg></a>
</div>
<img class="banner" src="{{ '/pe-aio-gateway-header.jpg' | relative_url }}" alt="星座型PE-AIOと3キャラクター">
<details class="tag-guide" style="margin-bottom: 2rem; padding: 1rem; border: 1px solid #e2e8f0; border-radius: 8px;">
<summary style="cursor: pointer; font-weight: bold; padding: 0.5rem 0;">タグ解説（知性空間マッピング）</summary>
<div style="margin-top: 1rem; line-height: 1.6; font-size: 0.95rem;">
  <ul style="padding-left: 1.2rem; margin: 0;">
    <li>1st-EX（1st EX：Exploration / 探査）：プロトコルエンジニアリングの手法を用い、人間のあいまいな思考からSSOT（一次情報の正本）を削り出す知性創出フェーズ。</li>
    <li>2nd-EX（2nd EX：Exploitation / 活用）：削り出した核を、AI向け（機械可読な構造化）と人間向け（媒体ごとの切り口）に分光・翻訳してストック資産化するフェーズ。</li>
    <li>3rd-EX（3rd EX：Exchange / 交換）：蓄積された知性空間へ読者を導くため、AI主導でSNS等の外部フロー空間へ話題を放流・接続するフェーズ。（※フロー放流の実践・外周展開コンテンツ用タグ。今後追加されるフロー放流回に適用）</li>
    <li>Delivery：構築した知性空間を恒星系（スターシステム）としてWeb空間に資産配置し、外部の認知と繋ぐ配送・ナビゲーション。</li>
    <li>IGO：Information Gain Optimization（インフォメーションゲイン最適化）。AIの既知知識になぞらない、人間の一次体験・一次観測による情報差分（独自性・X軸）の実践記録。</li>
    <li>TAO：Topic Authority Optimization（トピックオーソリティ最適化）。主星を核として衛星群が結びついた知性体系（構造度・Y軸およびスターシステム完成度）の試行錯誤ログ。</li>
    <li>診断システム：非生成AI（Decision 1）と確定計算による、評価と生成を分離した診断ツールの実装・検証記録。</li>
  </ul>
</div>
</details>
<input id="search" type="search" placeholder="検索：キーワードを入力">
<div class="tags" id="tagbar"></div>
<button id="alltags">全てのタグを見る</button>
<h2>関連記事一覧</h2>
<div class="grid" id="cards">
{% for post in site.posts %}
<div class="card" data-tags="{{ post.tags | join: ' ' }}">
{% if post.image %}<a href="{{ post.url | relative_url }}"><img src="{{ post.image | relative_url }}" alt="{{ post.title }}"></a>{% endif %}
<h2><a href="{{ post.url | relative_url }}">{{ post.title }}</a></h2>
<p>{{ post.description }}</p>
<div class="meta">{% for tag in post.tags %}<span class="chip">{{ tag }}</span>{% endfor %}<span class="chip">{{ post.date | date: "%Y-%m-%d" }}</span></div>
</div>
{% endfor %}
</div>
<script>
var cards=[].slice.call(document.querySelectorAll('.card'));
var counts={};
cards.forEach(function(c){c.dataset.tags.split(' ').forEach(function(t){if(t)counts[t]=(counts[t]||0)+1;});});
var definedTags=['1st-EX','2nd-EX','3rd-EX','Delivery','IGO','TAO','診断システム'];
definedTags.forEach(function(t){if(!(t in counts))counts[t]=0;});
var sorted=Object.keys(counts).sort(function(a,b){return counts[b]-counts[a]||definedTags.indexOf(a)-definedTags.indexOf(b);});
var bar=document.getElementById('tagbar');var expanded=false;var active=null;
function renderTags(){
  bar.innerHTML='';
  (expanded?sorted:sorted.slice(0,5)).forEach(function(t){
    var b=document.createElement('button');b.className='tag'+(active===t?' active':'');b.textContent=t;
    b.onclick=function(){active=(active===t?null:t);renderTags();filter();};
    bar.appendChild(b);
  });
  document.getElementById('alltags').textContent=expanded?'タグを閉じる':'全てのタグを見る';
}
function filter(){
  var q=document.getElementById('search').value;
  cards.forEach(function(c){
    var ok=(!active||c.dataset.tags.split(' ').indexOf(active)>=0)&&(!q||c.textContent.indexOf(q)>=0);
    c.style.display=ok?'':'none';
  });
}
document.getElementById('alltags').onclick=function(){expanded=!expanded;renderTags();};
document.getElementById('search').addEventListener('input',filter);
renderTags();
</script>
