---
title: PE-AIO Showcase | 関連記事
---
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-P2XNZ2KB"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
</script>
<style>
body{background:#f2f7fb;font-family:sans-serif}
.wrap{max-width:900px;margin:0 auto;padding:24px}
.site{color:#2456c8;font-weight:bold;font-size:24px;border-bottom:1px solid #c9d6ee;padding-bottom:8px}
.label{color:#1a9e6b;font-weight:bold;margin-top:24px}
h1{font-size:44px;margin:4px 0}
.sns span{display:inline-block;background:#111;color:#fff;border-radius:50%;width:44px;height:44px;line-height:44px;text-align:center;font-weight:bold;margin-right:10px}
.wrap img.banner{width:100%;border-radius:16px;margin:24px 0}
#search{width:100%;padding:14px 20px;border-radius:999px;border:1px solid #c9d6ee;font-size:16px;box-sizing:border-box}
.tags{margin:16px 0}
.tag{display:inline-block;background:#eef1f6;border-radius:999px;padding:6px 14px;margin:0 6px 8px 0;cursor:pointer;border:none;font-size:15px}
#alltags{color:#2456c8;cursor:pointer;background:none;border:none;font-size:16px;padding:0}
.card{background:#fff;border:1px solid #dbe4f0;border-radius:16px;padding:20px;margin:20px 0}
.thumb{background:#101a3a;color:#c9d2ee;border-radius:12px;padding:36px 20px}
.card h2{font-size:26px;margin:16px 0 6px}
.card p{color:#555;margin:0 0 12px}
.chip{display:inline-block;background:#eef1f6;border-radius:999px;padding:5px 12px;margin-right:6px;font-size:14px}
</style>
<div class="wrap">
<div class="site">PE-AIO Showcase | 関連記事</div>
<div class="label">プロトコルエンジニアリング</div>
<h1>PE-AIO Showcase</h1>
<div class="sns"><a href="https://x.com/UDIHYvCdbw37569"><span>X</span></a><a href="https://www.reddit.com/user/Eito_Atsuta/"><span>R</span></a><a href="https://linktr.ee/atsuta.eito"><span>L</span></a></div>
<img class="banner" src="pe-aio-gateway-header.jpg" alt="星座型PE-AIOと3キャラクター">
<input id="search" type="search" placeholder="検索：キーワードを入力">
<div class="tags" id="tagbar"></div>
<button id="alltags">全てのタグを見る</button>
<h2>関連記事一覧</h2>
<div id="cards">
<div class="card" data-tags="診断システム 連載 note">
<div class="thumb">ヘッダー画像サムネイル</div>
<h2>第1話「話題づくり」から「知性づくり」へ</h2>
<p>診断システムの全体像と三者の役割。</p>
<span class="chip">診断システム</span><span class="chip">連載</span><span class="chip">note</span><span class="chip">2026-12-xx</span>
</div>
<div class="card" data-tags="診断システム 連載 Qiita">
<div class="thumb">ヘッダー画像サムネイル</div>
<h2>第2話 AIとの衝突から『真の四象限』が見えた</h2>
<p>Decision 1で最初の81.5点を測るまで。</p>
<span class="chip">診断システム</span><span class="chip">連載</span><span class="chip">Qiita</span><span class="chip">2026-12-xx</span>
</div>
</div>
</div>
<script>
var cards=[].slice.call(document.querySelectorAll('.card'));
var counts={};
cards.forEach(function(c){c.dataset.tags.split(' ').forEach(function(t){counts[t]=(counts[t]||0)+1;});});
var sorted=Object.keys(counts).sort(function(a,b){return counts[b]-counts[a];});
var bar=document.getElementById('tagbar');var expanded=false;var active=null;
function renderTags(){
  bar.innerHTML='';
  (expanded?sorted:sorted.slice(0,5)).forEach(function(t){
    var b=document.createElement('button');b.className='tag';b.textContent=t;
    b.onclick=function(){active=(active===t?null:t);filter();};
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
