import sys
import ply.yacc as yacc
from lexico_provisorio import tokens, lexer

def p_programa(p):
    "Programa : PROGRAM ID NL ListInstr END"
    p[0] = ('programa', p[2], p[4])

def p_listinstr1(p):  # recursiva
    "ListInstr : ListInstr Instr"
    p[0] = p[1] + [p[2]]  # o + so junta lista com lista, por isso [p[2]]

def p_listinstr2(p):  # vazia
    "ListInstr :"
    p[0] = []

def p_instr_print(p):
    "Instr : PRINT TIMES COMMA ListOut NL"
    p[0] = ('print', p[4])  # so interessa o que vem de ListOut

def p_instr_integer(p):
    "Instr : INTEGER IdVar NL"
    p[0] = ('int', p[2])

def p_instr_read(p):
    "Instr : READ TIMES COMMA IdVar NL"
    p[0] = ('read', p[4])

def p_instr_atrib(p):
    "Instr : Var ASSIGN Expr NL"
    p[0] = ('atrib', p[1], p[3])

def p_expr1(p):  # recursiva
    "Expr : Expr TIMES Fator"
    p[0] = ('mul', p[1], p[3])

def p_expr2(p):  # base
    "Expr : Fator"
    p[0] = p[1]

def p_fator_num(p):
    "Fator : INTNUM"
    p[0] = ('num', p[1])

def p_fator_var(p):
    "Fator : Var"
    p[0] = ('var', p[1])

def p_idvar1(p):  # recursiva
    "IdVar : IdVar COMMA Var"
    p[0] = p[1] + [p[3]]  # o p[1] e a lista de IdVar ate aqui

def p_idvar2(p):  # base
    "IdVar : Var"
    p[0] = [p[1]]  # aqui precisa ser uma lista, por isso []

def p_var(p):
    "Var : ID"
    p[0] = p[1]

def p_listout1(p):  # recursiva
    "ListOut : ListOut COMMA Item"
    p[0] = p[1] + [p[3]]

def p_listout2(p):  # base
    "ListOut : Item"
    p[0] = [p[1]]

def p_item_string(p):
    "Item : STRING"
    p[0] = ('string', p[1])

def p_item_var(p):
    "Item : Var"
    p[0] = ('var', p[1])


parser = yacc.yacc(debug=False, write_tables=False)


def analisar_sintaxe(texto):
    """Devolve a AST, ou None se houver erro sintatico."""
    parser.success = True
    # provisorio: retira o NL final depois do END (ponto em aberto com o amigo)
    ast = parser.parse(texto.rstrip(), lexer=lexer)
    return ast if parser.success else None


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        print(analisar_sintaxe(f.read()))

# TODO: p_error (mensagem com a linha e o token inesperado)

# O parser fica pronto com esta linha, depois de definidas as regras:
# parser = yacc.yacc(write_tables=False)
