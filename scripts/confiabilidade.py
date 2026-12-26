"""Calcular pass@k e pass^k por tarefa e na média, sem rede ou dependências."""
import argparse
import json
from fractions import Fraction
from math import comb
from pathlib import Path


def sem_duplicatas(pares):
    obj = {}
    for chave, valor in pares:
        if chave in obj:
            raise ValueError("Identificador de tarefa duplicado")
        obj[chave] = valor
    return obj


def calcular(dados, k):
    if type(k) is not int or k < 1:
        raise ValueError("k deve ser um inteiro positivo")
    if not isinstance(dados, dict) or not dados:
        raise ValueError("Informe um objeto JSON com pelo menos uma tarefa")
    linhas = {}
    for i, (nome, resultados) in enumerate(dados.items(), 1):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("Identificador de tarefa vazio")
        if not isinstance(resultados, list) or len(resultados) < k:
            raise ValueError(f"Tarefa {i} requer uma lista com pelo menos k resultados")
        if not all(type(v) is int and v in (0, 1) for v in resultados):
            raise ValueError(f"Tarefa {i} requer apenas os inteiros 0 e 1")
        n, c = len(resultados), sum(resultados)
        total = comb(n, k)
        linhas[nome] = {
            "n": n, "acertos": c, "taxa": c / n,
            f"pass@{k}": float(Fraction(total - comb(n - c, k), total)),
            f"pass^{k}": float(Fraction(comb(c, k), total)),
        }
    media = {m: sum(l[m] for l in linhas.values()) / len(linhas)
             for m in ("taxa", f"pass@{k}", f"pass^{k}")}
    return {"k": k, "tarefas": len(linhas), "media_por_tarefa": media,
            "por_tarefa": linhas}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("arquivo", type=Path, help="JSON com ID fictício por tarefa e lista de 0 ou 1")
    cli.add_argument("-k", type=int, required=True, help="Tamanho do grupo de tentativas")
    args = cli.parse_args()
    try:
        dados = json.loads(args.arquivo.read_text(encoding="utf-8"),
                           object_pairs_hook=sem_duplicatas)
        print(json.dumps(calcular(dados, args.k), indent=2))
    except (OSError, ValueError) as erro:
        cli.error(str(erro))


if __name__ == "__main__":
    main()
