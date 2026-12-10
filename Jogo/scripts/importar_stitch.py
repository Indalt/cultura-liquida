"""Importa o zip do Stitch ja extraido em 03_artefatos/stitch: biblioteca de SVG, telas leves (PNG embutido vira arquivo) e manifesto-assets.json."""
import os, re, json, base64, shutil, glob
J = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace(chr(92), "/")
S = J + "/03_artefatos/stitch/stitch_caderno_mestre_de_produ_o_visual"
os.makedirs(J + "/04_assets/svg", exist_ok=True)
os.makedirs(J + "/04_assets/img", exist_ok=True)
os.makedirs(J + "/05_telas-stitch", exist_ok=True)
# nomes sem acento perdidos na exportacao do Stitch -> nome limpo
NOMES = {"p_ssaros_e_vento": "passaros_e_vento", "crian_as_articul_veis": "criancas_articulaveis",
         "personagem_articul_vel_m_os_livres": "personagem_articulavel_maos_livres", "objetos_de_m_o_avulsos": "objetos_de_mao_avulsos",
         "13_caba_a_sotet_e_senetwet": "13_cabaca_sotet_e_senetwet", "11_pote_de_dolo_e_caba_a": "11_pote_de_dolo_e_cabaca",
         "08_forno_c_nico_e_alambique": "08_forno_conico_e_alambique", "forno_de_caju_na_e_banho_maria": "forno_de_cajuina_e_banho_maria"}
man = {"svg": [], "img": [], "telas": []}

# 1) SVGs -> biblioteca, com os ids de grupo (partes articulaveis)
for d in sorted(glob.glob(S + "/svg_*")):
    nome = NOMES.get(os.path.basename(d)[4:], os.path.basename(d)[4:])
    src = d + "/screen.svg"
    txt = open(src, encoding="utf-8").read()
    ids = re.findall(r'<g id="([^"]+)"', txt)
    vb = re.search(r'viewBox="([^"]+)"', txt).group(1)
    shutil.copy(src, J + "/04_assets/svg/%s.svg" % nome)
    man["svg"].append({"arquivo": "04_assets/svg/%s.svg" % nome, "origem": "stitch/" + os.path.basename(d), "viewBox": vb, "grupos": ids, "bytes": len(txt.encode())})

# 2) telas HTML -> copia leve (PNG embutido vira arquivo) em 05_telas-stitch
for d in sorted(glob.glob(S + "/*/code.html")):
    pasta = os.path.basename(os.path.dirname(d))
    txt = open(d, encoding="utf-8").read()
    titulo = re.search(r"<title>([^<]*)", txt).group(1)
    n = 0
    def troca(m):
        global n
        n += 1
        nome = "%s_%d.png" % (pasta, n)
        open(J + "/04_assets/img/" + nome, "wb").write(base64.b64decode(m.group(1)))
        man["img"].append({"arquivo": "04_assets/img/" + nome, "extraida_de": pasta})
        return "../04_assets/img/" + nome
    leve = re.sub(r"data:image/png;base64,([A-Za-z0-9+/=]+)", troca, txt)
    open(J + "/05_telas-stitch/%s.html" % pasta, "w", encoding="utf-8", newline="\n").write(leve)
    man["telas"].append({"arquivo": "05_telas-stitch/%s.html" % pasta, "titulo": titulo.strip(), "bytes_original": len(txt.encode()), "bytes_leve": len(leve.encode()),
                         "usa_cdn": bool(re.search(r"https?://(cdn|fonts)\.", txt)), "imagens_extraidas": n})
json.dump(man, open(J + "/manifesto-assets.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(man["svg"]), "svg;", len(man["telas"]), "telas;", len(man["img"]), "imagens")
for i in man["img"]:
    print(i["arquivo"], os.path.getsize(J + "/" + i["arquivo"]))
print("cdn:", sorted({t["titulo"][:20] for t in man["telas"] if t["usa_cdn"]})[:3], sum(t["usa_cdn"] for t in man["telas"]), "de", len(man["telas"]))
