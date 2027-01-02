#!/usr/bin/env python3
# Melhora as fichas estaticas anime/<slug>/index.html (paginas do Google):
# insere antes do </main> um bloco com Compartilhar, link pra ficha
# completa no catalogo e trailer sob demanda (so busca na AniList e
# embute o YouTube quando a pessoa aperta o botao; nada carrega antes).
# Idempotente: rodar de novo nao duplica. Rodar na raiz do repo.
import glob

MARCA = "<!-- ficha-completa-v1 -->"

BLOCO = MARCA + """
<div class="ficha-extra" style="margin:22px 0;display:flex;flex-wrap:wrap;gap:10px">
  <button type="button" id="fichaTrailerBtn" style="background:#e63946;color:#fff;border:0;border-radius:12px;padding:13px 20px;font:inherit;font-weight:800;cursor:pointer">▶ Ver trailer oficial</button>
  <a href="/catalogo/" style="background:#141824;color:#fff;border:1px solid #2a2f45;border-radius:12px;padding:13px 20px;font-weight:800;text-decoration:none">Abrir ficha completa no Mu na Veia</a>
  <button type="button" id="fichaShareBtn" style="background:#141824;color:#fff;border:1px solid #2a2f45;border-radius:12px;padding:13px 20px;font:inherit;font-weight:800;cursor:pointer">🔗 Compartilhar</button>
</div>
<div id="fichaTrailerBox"></div>
<script>
(function(){
  var titulo=(document.querySelector("h1")||{}).textContent||document.title;
  var share=document.getElementById("fichaShareBtn");
  if(share) share.addEventListener("click",function(){
    var url=location.href;
    if(navigator.share){ navigator.share({title:titulo+" — Mu na Veia",url:url}).catch(function(){}); }
    else if(navigator.clipboard){ navigator.clipboard.writeText(url).then(function(){
      share.textContent="✓ Link copiado";
      setTimeout(function(){ share.textContent="🔗 Compartilhar"; },2500);
    }).catch(function(){}); }
  });
  var btn=document.getElementById("fichaTrailerBtn");
  var box=document.getElementById("fichaTrailerBox");
  if(!btn||!box) return;
  btn.addEventListener("click",function(){
    btn.disabled=true; btn.textContent="⏳ Buscando trailer…";
    var query="query($s:String){Media(search:$s,type:ANIME){trailer{id site}}}";
    fetch("https://graphql.anilist.co",{method:"POST",
      headers:{"Content-Type":"application/json","Accept":"application/json"},
      body:JSON.stringify({query:query,variables:{s:titulo}})})
    .then(function(r){ return r.json(); })
    .then(function(j){
      var t=j&&j.data&&j.data.Media&&j.data.Media.trailer;
      if(t&&t.id&&t.site==="youtube"){
        box.innerHTML='<div style="position:relative;aspect-ratio:16/9;margin:14px 0;border-radius:14px;overflow:hidden;background:#000">'+
          '<iframe src="https://www.youtube-nocookie.com/embed/'+t.id+'?autoplay=1&rel=0" title="Trailer oficial" '+
          'style="position:absolute;inset:0;width:100%;height:100%;border:0" '+
          'allow="accelerometer; autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe></div>';
        btn.style.display="none";
      }else{
        box.innerHTML='<p>Sem trailer oficial cadastrado pra este anime.</p>';
        btn.style.display="none";
      }
    })
    .catch(function(){
      box.innerHTML='<p>Não consegui buscar o trailer agora. Tenta de novo em instantes.</p>';
      btn.disabled=false; btn.textContent="▶ Ver trailer oficial";
    });
  });
})();
</script>
"""

mudou = 0
total = 0
for caminho in sorted(glob.glob("anime/*/index.html")):
    total += 1
    with open(caminho, encoding="utf-8") as f:
        html = f.read()
    if MARCA in html or "</main>" not in html:
        continue
    novo = html.replace("</main>", BLOCO + "</main>", 1)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(novo)
    mudou += 1
print(f"paginas anime: {total} | fichas melhoradas: {mudou}")
