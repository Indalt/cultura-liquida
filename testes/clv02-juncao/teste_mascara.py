"""O dado pessoal que vem no título ou no resumo de uma obra não entra na Entrada, e o portão o acusa sem o repetir."""
import sys
from pathlib import Path
from types import SimpleNamespace as N

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import recorte  # noqa: E402
from procurar_dado_pessoal import achar, mascarar  # noqa: E402

PERFIL, EMAIL = "@" + "fulanaficticia", "fulana" + "@" + "exemplo.org"
gravado = {}
recorte.deduplicar.registrar = lambda indice, **k: (gravado.update(k["extra"]) or ("EN-9999", True))
peg = N(en_por_identificador={}, ligar=lambda *a, **k: None, acrescentar=lambda *a, **k: True)
reg = N(indice=N(pegadas=peg, retirado=lambda i: None, achar=lambda i, u: None), raiz=recorte.RAIZ, gravar=False,
        ex=N(origem=lambda *a: {}, saidas=[]), retirados=0, fora=0)
item = {"identificador": "x:1", "url": "https://exemplo.example/1", "titulo": f"A cajuína segundo {PERFIL}",
        "resumo": f"Estudo da cajuína do Piauí divulgado por {PERFIL} ({EMAIL}).", "ano": 2020}
recorte.entradas(reg, {"id": "RC-9999", "consulta": "CO-0001", "ambiente": "AM-0021"}, [item])
texto = f"{gravado.get('titulo')}\n{gravado.get('citacao_resumo')}"
assert "cajuína" in texto.lower() and "omitido]" in texto, "a Entrada perdeu o texto ou a marca da omissão"
assert not achar(texto), "dado pessoal gravado na Entrada"
assert not achar(mascarar(f"entrada/EN-1.json:18: @perfil: {PERFIL}")), "o portão repetiria o dado"
print("dado pessoal omitido na Entrada e no portão")
