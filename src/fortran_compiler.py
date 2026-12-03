"""Compilador de Fortran 77 para a EWVM.

Uso: python fortran_compiler.py [-o saida.vm] [--ir] [-O] programa.f
"""
import argparse
import os
import sys

from lexico import lexer
from sintatico import parser
from semantico import analisar
from gerador import gerar


def main():
    ap = argparse.ArgumentParser(description="Compilador Fortran 77 -> EWVM")
    ap.add_argument("fonte", help="ficheiro Fortran (.f)")
    ap.add_argument("-o", dest="saida", help="ficheiro .vm de saida")
    ap.add_argument("--ir", action="store_true", help="imprime a representacao intermedia")
    ap.add_argument("-O", dest="otimizar", action="store_true", help="ativa otimizacoes")
    args = ap.parse_args()

    saida = args.saida or os.path.splitext(args.fonte)[0] + ".vm"

    with open(args.fonte, "r") as f:
        texto = f.read()

    # TODO: pre-processar o texto (descartar linhas de comentario C / *)
    arvore = parser.parse(texto, lexer=lexer)
    tabela, erros = analisar(arvore)
    if erros:
        for e in erros:
            print(e, file=sys.stderr)
        sys.exit(1)

    codigo = gerar(arvore, tabela)
    with open(saida, "w") as f:
        f.write("\n".join(codigo) + "\n")


if __name__ == "__main__":
    main()
