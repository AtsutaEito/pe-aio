---
layout: showcase
title: PE-AIO Showcase | 関連記事
description: PE-AIO関連記事のショーケース。記事から積み上げて読む。
permalink: /showcase.html
---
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
var sorted=Object.keys(counts).sort(function(a,b){return counts[b]-counts[a];});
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
