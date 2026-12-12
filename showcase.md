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
.sns span{display:inline-flex;align-items:center;justify-content:center;background:#111;border-radius:50%;width:44px;height:44px;margin-right:10px}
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
<div class="sns">
<a href="https://x.com/3wip_eito" target="_blank" rel="noopener" aria-label="X"><span><img src="https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/x.svg" alt="X" width="20" height="20" style="filter:invert(1)"></span></a>
<a href="https://www.instagram.com/3wip_eito" target="_blank" rel="noopener" aria-label="Instagram"><span><img src="https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/instagram.svg" alt="Instagram" width="20" height="20" style="filter:invert(1)"></span></a>
<a href="https://www.threads.com/@3wip_eito" target="_blank" rel="noopener" aria-label="Threads"><span><img src="https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/threads.svg" alt="Threads" width="20" height="20" style="filter:invert(1)"></span></a>
<a href="https://www.youtube.com/@eito.atsuta" target="_blank" rel="noopener" aria-label="YouTube"><span><img src="https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/youtube.svg" alt="YouTube" width="20" height="20" style="filter:invert(1)"></span></a>
</div>
<img class="banner" src="pe-aio-gateway-header.jpg" alt="星座型PE-AIOと3キャラクター">
<input id="search" type="search" placeholder="検索：キーワードを入力">
<div class="tags" id="tagbar"></div>
<button id="alltags">全てのタグを見る</button>
<h2>関連記事一覧</h2>
<div id="cards">
{% for post in site.posts %}
<div class="card" data-tags="{{ post.tags | join: ' ' }}">
<div class="thumb">ヘッダー画像サムネイル</div>
<h2><a href="{{ post.url | relative_url }}">{{ post.title }}</a></h2>
<p>{{ post.description }}</p>
{% for tag in post.tags %}<span class="chip">{{ tag }}</span>{% endfor %}<span class="chip">{{ post.date | date: "%Y-%m-%d" }}</span>
</div>
{% endfor %}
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
{% include footer.html %}
