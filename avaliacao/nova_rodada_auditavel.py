"""Nova rodada dos 21 casos, com registros completos e separados do ensaio de 18/11."""

import csv
import hashlib
import json
import math
import statistics
import sys
import time
from datetime import datetime
from pathlib import Path
from subprocess import check_output

import avaliar_mensagens as avaliador


RAIZ = Path(__file__).resolve().parent.parent
GABARITO = RAIZ / "avaliacao" / "perguntas_ineditas.csv"
SAIDA = RAIZ / "avaliacao" / "resultados" / f"nova_rodada_{datetime.now():%Y%m%d_%H%M%S}"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    with GABARITO.open(encoding="utf-8-sig", newline="") as arquivo:
        casos = list(csv.DictReader(arquivo, delimiter=";"))
    assert len(casos) == len({caso["id"] for caso in casos}) == 21
    SAIDA.mkdir(parents=True, exist_ok=False)
    commit = check_output(["git", "rev-parse", "HEAD"], cwd=RAIZ, text=True).strip()
    metadados = {
        "tipo": "nova rodada; não reproduz a execução de 18/11/2026",
        "inicio": datetime.now().astimezone().isoformat(),
        "commit_base": commit,
        "arquivos_sha256": {str(p.relative_to(RAIZ)): sha256(p) for p in
            (GABARITO, RAIZ / "ai_config/ai_service.py", RAIZ / "handlers/core.py",
             RAIZ / "avaliacao/avaliar_mensagens.py", Path(__file__))},
        "modelos_configurados": ["gemini-3.1-flash-lite", "gemini-3.5-flash-lite"],
        "parametros_geracao": "não definidos explicitamente no código",
        "casos": 21, "repeticoes": 1, "pausa_segundos": 1,
        "estado_inicial": avaliador.ESTADO_INICIAL,
        "criterio": "o mesmo comparar() e acoes_da_intencao() do avaliador original",
    }
    (SAIDA / "protocolo.json").write_text(json.dumps(metadados, ensure_ascii=False, indent=2), encoding="utf-8")
    (SAIDA / "perguntas_ineditas.csv").write_bytes(GABARITO.read_bytes())

    chamada_original = avaliador.ai_service.client.models.generate_content
    chamadas = []

    def registrar_chamada(*args, **kwargs):
        modelo = kwargs.get("model")
        try:
            resposta = chamada_original(*args, **kwargs)
        except Exception as erro:
            chamadas.append({"modelo": modelo, "erro": f"{type(erro).__name__}: {erro}"})
            raise
        chamadas.append({"modelo": modelo, "texto_bruto": resposta.text})
        return resposta

    avaliador.ai_service.client.models.generate_content = registrar_chamada
    resultados = []
    with (SAIDA / "execucoes.jsonl").open("w", encoding="utf-8") as arquivo:
        for caso in casos:
            chamadas.clear()
            inicio = datetime.now().astimezone().isoformat()
            resultado = avaliador.rodar_uma(caso)
            registro = {
                "id": caso["id"], "inicio": inicio,
                "mensagem": caso["mensagem"], "categoria": caso["categoria"],
                "acoes_esperadas": caso["acoes_esperadas"],
                "estado_esperado": avaliador.estado_esperado(json.loads(caso["estado_esperado"])),
                "estado_inicial": avaliador.ESTADO_INICIAL,
                "chamadas_modelo": list(chamadas),
                "intencao_interpretada": avaliador._ultima.get("intencao"),
                "estado_final_observado": avaliador.estado_atual(),
                **resultado,
            }
            arquivo.write(json.dumps(registro, ensure_ascii=False) + "\n")
            arquivo.flush()
            resultados.append(registro)
            print(f"{caso['id']}: {'OK' if resultado['acerto'] else 'ERRO'} ({resultado['tempo_s']:.2f} s)", flush=True)
            if chamadas and all("erro" in chamada for chamada in chamadas):
                (SAIDA / "ABORTADA.txt").write_text(
                    "Nenhum modelo respondeu ao primeiro caso. Esta tentativa não é uma rodada válida.\n",
                    encoding="utf-8",
                )
                print("Rodada abortada: nenhuma resposta do serviço de IA.", file=sys.stderr)
                return 1
            time.sleep(1)
    tempos = sorted(r["tempo_s"] for r in resultados)
    resumo = {"casos": len(resultados), "acertos": sum(r["acerto"] for r in resultados),
              "media_s": statistics.mean(tempos), "mediana_s": statistics.median(tempos),
              "p95_s": tempos[math.ceil(len(tempos) * 0.95) - 1],
              "metodo_p95": "posto mais próximo",
              "fim": datetime.now().astimezone().isoformat()}
    (SAIDA / "resumo.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=2), encoding="utf-8")
    print(SAIDA)


if __name__ == "__main__":
    sys.exit(main())
