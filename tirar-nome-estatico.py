#!/usr/bin/env python3
# Tira o nome pessoal do dono das páginas estáticas de SEO
# (anime/<slug>/ e noticias/<slug>/), se aparecer em alguma.
# Rodar na raiz do repo julio9mm/munaveia.
import glob, re

trocas = [
    ("feito por <b>Julio Oliveira</b>", "feito pela <b>equipe do Mu na Veia</b>"),
    ("feito por Julio Oliveira", "feito pela equipe do Mu na Veia"),
    ("Julio Oliveira", "equipe do Mu na Veia"),
]
mudou = []
for caminho in sorted(glob.glob("anime/*/index.html") + glob.glob("noticias/*/index.html")):
    with open(caminho, encoding="utf-8") as f:
        html = f.read()
    if not re.search(r"julio", html, re.I):
        continue
    novo = html
    for old, new in trocas:
        novo = novo.replace(old, new)
    novo = re.sub(r"pedido do Julio", "pedido do dono do site", novo)
    if novo != html:
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(novo)
        mudou.append(caminho)
print(f"paginas estaticas com nome trocado: {len(mudou)}")
for c in mudou[:20]:
    print(c)
