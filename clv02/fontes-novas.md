# Fontes novas nas buscas de rotina (17/12/2026)

Entraram na agenda das rotinas, desligadas até o acesso ser medido: AM-0005 (Biblioteca Digital Curt Nimuendajú), AM-0011, AM-0012 e AM-0013 (hemerotecas estaduais) e AM-0070 (grupo de discussão nimuendaju, registrado em 17/12/2026 a pedido de Vicente, fora do catálogo de 15/10). AM-0001 (Hemeroteca Digital Brasileira) segue como via assistida: o portal responde 403 a robôs e essa proteção não se contorna.

O leitor de feed (`scripts/adaptador_feed.py`, RSS e Atom) foi feito para AM-0005 e AM-0070. Seus testes usam páginas sintéticas em endereços `.example`, porque os endereços reais ainda não abriram neste ambiente; nenhuma resposta real foi gravada.

## O que falta para ligar

1. Confirmar a mudança do caso travado "gerar_anexo_e: o Anexo E da v0.3 é o de ambientes/" (de 69 para 70 ambientes, por causa do AM-0070), com `python3 scripts/trava_testes.py --confirmar`.
2. Abrir na rede os endereços www.etnolinguistica.org, groups.google.com e os das hemerotecas estaduais.
3. Para cada fonte: ler robots.txt e os termos, conferir se há feed, escrever a ficha de acesso, preencher `base` em `ambientes/adaptadores.json` e gravar uma resposta real com `scripts/recorte.py --gravar-fixtures`.
4. Ligar a linha em `ambientes/rotinas.json` com teto e cadência tirados da ficha e refazer `scripts/calibrar_cadencia.py --gravar`.
5. Nas hemerotecas estaduais, escolher pelo protocolo medido o leitor (um por protocolo) ou a via assistida.
6. Levar o ramo de trabalho ao main com a palavra de Vicente.
