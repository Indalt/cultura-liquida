"""Gera galeria.html (offline) a partir do manifesto-assets.json."""
import os, json, html
J = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace(chr(92), "/")
m = json.load(open(J + "/manifesto-assets.json", encoding="utf-8"))
cards = []
for s in m["svg"]:
    nome = s["arquivo"].split("/")[-1][:-4].replace("_", " ")
    grupos = ", ".join(s["grupos"])
    cards.append('<figure><div class="img"><img src="%s" alt="%s"></div><figcaption><b>%s</b><small>%d grupos: %s</small></figcaption></figure>'
                 % (s["arquivo"], html.escape(nome), html.escape(nome), len(s["grupos"]), html.escape(grupos)))
telas = "".join('<tr><td><a href="%s">%s</a></td><td>%d KB</td><td>%d KB</td><td>%s</td></tr>' % (
    t["arquivo"], html.escape(t["titulo"]), t["bytes_original"] // 1024, t["bytes_leve"] // 1024, "sim" if t["usa_cdn"] else "nao") for t in m["telas"])
doc = """<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Galeria do mockup - Eles Vivem</title><style>
:root{--bg:#FCF9F3;--ink:#1C1C18;--mut:#47473D;--card:#fff;--line:#C9C7B9;--pri:#3E411D;--sec:#88503A;--ter:#695E2B}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.45 system-ui,"Segoe UI",sans-serif}main{max-width:1000px;margin:0 auto;padding:22px 16px 40px}
h1{font-size:22px;margin:0}h2{font-size:16px;margin:26px 0 6px}.s{color:var(--mut);margin:2px 0 14px;font-size:13px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px}figure{margin:0;background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden}
.img{background:#F1EDE8;padding:10px}.img img{width:100%;height:140px;object-fit:contain;display:block}figcaption{padding:8px 12px 12px;display:flex;flex-direction:column;gap:2px}
small{color:var(--mut);font-size:11px;word-break:break-word}.sw{display:flex;gap:8px;flex-wrap:wrap}.sw span{border-radius:999px;padding:6px 12px;font-size:12px;border:1px solid var(--line)}
table{border-collapse:collapse;width:100%;font-size:13px;background:var(--card);border:1px solid var(--line);border-radius:12px}th,td{text-align:left;padding:6px 10px;border-bottom:1px solid var(--line)}
a{color:var(--sec)}
</style></head><body><main>
<h1>Galeria do mockup - Eles Vivem</h1>
<p class="s">@@NS@@ esqueletos SVG do design (Stitch), a paleta "Saberes Vivos" e as @@NT@@ telas. Tudo local: esta pagina abre sem internet; as telas Stitch ainda precisam de internet.</p>
<h2>Paleta Saberes Vivos (do design system)</h2>
<div class="sw"><span style="background:#3E411D;color:#fff">primaria #3E411D</span><span style="background:#88503A;color:#fff">secundaria #88503A</span><span style="background:#695E2B;color:#fff">terciaria #695E2B</span><span style="background:#FEB59A">cont. secundaria #FEB59A</span><span style="background:#B9AB70">cont. terciaria #B9AB70</span><span style="background:#FCF9F3">fundo #FCF9F3</span></div>
<h2>Esqueletos SVG (partes articulaveis por grupo)</h2><div class="grid">@@CARDS@@</div>
<h2>Telas exportadas do Stitch</h2>
<p class="s">Copias leves em 05_telas-stitch (imagem pesada separada). "Internet" = ainda carregam Tailwind, fontes e imagens de servidores do Google.</p>
<table><tr><th>tela</th><th>original</th><th>leve</th><th>internet</th></tr>@@TELAS@@</table>
</main></body></html>"""
doc = doc.replace("@@NS@@", str(len(m["svg"]))).replace("@@NT@@", str(len(m["telas"]))).replace("@@CARDS@@", "".join(cards)).replace("@@TELAS@@", telas)
open(J + "/galeria.html", "w", encoding="utf-8").write(doc)
print("ok")
