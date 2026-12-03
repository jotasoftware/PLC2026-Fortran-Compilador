"""Analise lexica (ply.lex): transforma o texto Fortran numa lista de tokens."""
import re
import ply.lex as lex

# TODO: conjunto de palavras reservadas (reserved)
# TODO: lista tokens (os nomes combinados: ID, INTNUM, STRING, NL, ...)
# TODO: regras t_... (simples e em funcao)
# TODO: t_ignore, t_error

# O lexer fica pronto com esta linha, depois de definidas as regras:
# lexer = lex.lex(reflags=re.IGNORECASE)
