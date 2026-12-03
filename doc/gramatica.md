# Gramatica

G = (N, T, S, P)

## T (terminais)

PROGRAM, END, INTEGER, PRINT, TIMES, COMMA, ID, STRING, NL

## N (nao terminais)

Programa, ListInstr, Instr, IdVar, Var, ListOut, Item

## S (simbolo inicial)

Programa

## P (producoes inicialmente)

```
    Programa  -> PROGRAM ID NL ListInstr END
    ListInstr -> ListInstr Instr | epsilon
    Instr     -> PRINT TIMES COMMA ListOut NL
            | INTEGER IdVar NL
    IdVar     -> IdVar COMMA Var | Var
    Var       -> ID
    ListOut   -> ListOut COMMA Item | Item
    Item      -> STRING
```

(Versao para o exemplo 1; vai crescendo a cada exemplo.)
