#!/usr/bin/env python3
# Troca o rodapé antigo das páginas estáticas de SEO (anime/<slug>/ e
# noticias/<slug>/) pelo rodapé novo de botões grandes (01/01/2027).
# Rodar na raiz do repo julio9mm/munaveia. Só mexe no <footer> dessas
# páginas; nenhum outro arquivo é tocado.
import glob, re, sys

NOVO = """<footer>
<style>
.mnv-foot{max-width:820px;margin:0 auto;padding:16px 18px 34px;text-align:center}
.mnv-foot-btns{display:flex;gap:12px;flex-wrap:wrap;justify-content:center}
.mnv-foot-btns a{display:inline-flex;align-items:center;justify-content:center;min-height:56px;
padding:14px 22px;background:#171b2e;border:1px solid #ff1e2d;border-radius:14px;color:#fff;
font-weight:800;font-size:16px;line-height:1.25;text-decoration:none;text-align:center}
.mnv-foot-btns a.mnv-insta{background:linear-gradient(90deg,rgba(255,30,45,.32),rgba(245,185,66,.18));
border:2px solid #f5b942}
.mnv-foot-legal{display:flex;gap:6px;flex-wrap:wrap;justify-content:center;align-items:center;margin-top:8px}
.mnv-foot-legal a{display:inline-flex;align-items:center;min-height:44px;padding:10px 8px;
color:#a9adc4;font-size:13.5px;font-weight:600;text-decoration:none}
.mnv-foot-copy{color:#767c9c;font-size:13px;margin:4px 0 0}
@media (max-width:640px){.mnv-foot-btns{display:grid;grid-template-columns:1fr}
.mnv-foot-btns a{width:100%;min-height:58px;font-size:16.5px}}
</style>
<div class="mnv-foot">
<nav class="mnv-foot-btns" aria-label="Links do Mu na Veia">
<a class="mnv-insta" href="https://www.instagram.com/portal.munaveia/" target="_blank" rel="noopener">📸 Instagram @portal.munaveia</a>
<a href="https://www.facebook.com/share/1Nu1c7u8D4/" target="_blank" rel="noopener">👍 Facebook Mu na Veia</a>
<a href="https://munaveia.com.br/contato/">✉️ Contato</a>
<a href="https://munaveia.com.br/sobre/">Sobre o Mu na Veia</a>
</nav>
<nav class="mnv-foot-legal" aria-label="Links legais">
<a href="https://munaveia.com.br/privacidade/">Política de Privacidade</a>
<span aria-hidden="true">·</span>
<a href="https://munaveia.com.br/termos/">Termos de Uso</a>
</nav>
<p class="mnv-foot-copy">© 2027 Mu na Veia · Projeto independente feito por fãs</p>
</div>
</footer>"""

padrao = re.compile(r"<footer>.*?</footer>", re.S)
mudou = 0
total = 0
for caminho in sorted(glob.glob("anime/*/index.html") + glob.glob("noticias/*/index.html")):
    total += 1
    with open(caminho, encoding="utf-8") as f:
        html = f.read()
    if "mnv-foot" in html:
        continue
    novo, n = padrao.subn(NOVO, html, count=1)
    if n != 1:
        print("SEM FOOTER:", caminho)
        continue
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(novo)
    mudou += 1
print(f"paginas estaticas: {total}, rodapes trocados: {mudou}")
if mudou == 0:
    sys.exit(1)
