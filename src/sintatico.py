"""Analise sintatica (ply.yacc): valida a gramatica e constroi a arvore (AST)."""
import ply.yacc as yacc
from lexico import tokens, lexer

# TODO: funcoes p_... (uma por producao).
#       A primeira funcao deve ser a do simbolo inicial (Programa).
# TODO: p_error (mensagem com a linha e o token inesperado)

# O parser fica pronto com esta linha, depois de definidas as regras:
# parser = yacc.yacc(write_tables=False)
