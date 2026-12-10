"""Gera os fundos de cena do Polo I (ambiente_base) com a API de imagem do Gemini ("Nano Banana"), em 06_jogo/cenas/<id>/ambiente_base.png.

Sem argumentos: so lista o que seria gerado e a estimativa de custo (nao chama a API).
Para gerar de verdade:  set GEMINI_API_KEY=...   (variavel de ambiente; NUNCA gravar a chave em arquivo desta pasta, que esta num repositorio publico)
    python scripts/gerar_imagens.py --gerar --modelo gemini-3.1-flash-lite-image --max 2 [--so 01_cauim]
Nao foi testado contra a API (nao ha chave neste computador): o formato da chamada segue a documentacao publica do Gemini (generateContent com imagem na resposta).
"""
import os, sys, json, base64, argparse, urllib.request, urllib.error

J = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Regras do guia do Stitch para o fundo: "fundo e piso 100% limpos, sem pessoas ou utensilios fixos"; "zero texto"; cena em camadas.
REGRA = ("Ilustracao vetorial plana e contemporanea, estilo editorial acolhedor, paleta terrosa (verde-oliva #3E411D, terracota #88503A, "
         "ouro-palha #695E2B, creme #FCF9F3). Vista frontal levemente elevada, formato vertical 3:4. "
         "Composicao em faixas: ceu e fundo distante no topo, agua ou paisagem no meio, e uma faixa de chao livre e plana na metade de baixo, "
         "onde depois entram personagens. O CENARIO DEVE ESTAR VAZIO: sem pessoas, sem animais, sem utensilios soltos, sem veiculos. "
         "Sem nenhum texto, letra, numero, placa ou logotipo. Comunidade contemporanea e viva, nao um museu e nao uma aldeia 'fora do tempo'.")

CENAS = [  # (id, descricao tirada do texto alternativo das telas do Stitch)
    ("01_cauim", "Roca de mandioca e terreiro comunitario a margem de um rio amazonico, em dia cotidiano."),
    ("02_cachaca", "Engenho rural com espaco para alambique de cobre e dornas de madeira, cana ao redor."),
    ("03_cajuina", "Quintal sombreado por cajueiros, com area de cozinha domestica ao ar livre e fogao a lenha de barro vazio."),
    ("04_chimarrao", "Varanda de convivio com mata de araucarias e ervais ao fundo."),
    ("05_alua", "Terreiro e praca de festa comunitaria no Nordeste, vazios, com bandeirinhas simples."),
    ("07_pulque", "Campo de magueyes e tinacal tradicional."),
    ("08_mezcal", "Palenque familiar em Oaxaca entre montanhas e agaves."),
    ("09_chicha", "Salao aberto de picanteria andina com mesas coletivas vazias."),
    ("10_viche", "Palafita e margem de rio no Pacifico afro-colombiano, mata umida ao fundo."),
    ("11_dolo", "Patio comunitario de Dolo em Burkina Faso, chao de terra batida."),
    ("12_buna", "Espaco aberto para cerimonia etiope de buna, capim fresco no chao."),
    ("13_mursik", "Terras altas do Quenia, area de preparo ao ar livre com folhagem."),
]
PRECO_ESTIMADO = {"gemini-3.1-flash-lite-image": 0.034, "gemini-2.5-flash-image": 0.039, "gemini-3.1-flash-image": 0.07, "gemini-3-pro-image": 0.134}  # US$/imagem 1K, a conferir na pagina de precos


def gerar(modelo, prompt, chave):
    url = "https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent" % modelo
    corpo = json.dumps({"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"responseModalities": ["IMAGE"]}}).encode()
    req = urllib.request.Request(url, corpo, {"Content-Type": "application/json", "x-goog-api-key": chave})
    with urllib.request.urlopen(req, timeout=180) as r:
        d = json.load(r)
    for c in d.get("candidates", []):
        for p in c.get("content", {}).get("parts", []):
            if "inlineData" in p:
                return base64.b64decode(p["inlineData"]["data"])
    raise RuntimeError("a resposta nao trouxe imagem: " + json.dumps(d)[:300])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gerar", action="store_true")
    ap.add_argument("--modelo", default="gemini-3.1-flash-lite-image")
    ap.add_argument("--max", type=int, default=2, help="teto de imagens nesta execucao")
    ap.add_argument("--so", help="gerar apenas este id, ex.: 01_cauim")
    a = ap.parse_args()
    cenas = [c for c in CENAS if not a.so or c[0] == a.so]
    preco = PRECO_ESTIMADO.get(a.modelo)
    alvo = cenas[:a.max] if a.gerar else cenas
    print("modelo:", a.modelo, "| cenas:", len(alvo), "| estimativa: US$ %.2f" % (len(alvo) * preco) if preco else "| preco desconhecido: conferir")
    chave = os.environ.get("GEMINI_API_KEY")
    for cid, desc in alvo:
        destino = os.path.join(J, "06_jogo", "cenas", cid, "ambiente_base.png")
        prompt = desc + " " + REGRA
        if not a.gerar:
            print("-", cid, "->", os.path.relpath(destino, J)); continue
        if not chave:
            sys.exit("falta a variavel de ambiente GEMINI_API_KEY")
        if os.path.exists(destino):
            print("-", cid, "ja existe, pulando"); continue
        try:
            img = gerar(a.modelo, prompt, chave)
        except urllib.error.HTTPError as e:
            sys.exit("erro %s da API: %s" % (e.code, e.read()[:300]))
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        open(destino, "wb").write(img)
        print("-", cid, "gerada:", len(img) // 1024, "KB")


main()
