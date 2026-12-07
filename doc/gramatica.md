# Gramatica

G = (N, T, S, P)

## T (terminais)

PROGRAM, END, INTEGER, PRINT, TIMES, COMMA, ID, STRING, NL

## N (nao terminais)

Programa, ListInstr, Instr, IdVar, Var, ListOut, Item

## S (simbolo inicial)

Programa

## P (producoes inicialmente)

EX01
```
    Programa  -> PROGRAM ID NL ListInstr END
    ListInstr -> ListInstr Instr | epsilon
    Instr     -> PRINT TIMES COMMA ListOut NL
                | INTEGER IdVar NL
    ListOut   -> ListOut COMMA Item | Item
    Item      -> STRING
    IdVar     -> IdVar COMMA Var | Var
    Var       -> ID
```

      PROGRAM FATORIAL
      INTEGER N, I, FAT
      PRINT *, 'Introduza um numero inteiro positivo:'
      READ *, N
      FAT = 1
      DO 10 I = 1, N
         FAT = FAT * I
   10 CONTINUE
      PRINT *, 'Fatorial de ', N, ': ', FAT
      END


EX02
```
    Programa  -> PROGRAM ID NL ListInstr END
    ListInstr -> ListInstr Instr | epsilon
    Instr     -> PRINT TIMES COMMA ListOut NL
                | INTEGER IdVar NL
                | READ TIMES COMMA IdVar NL
                | Var ASSIGN Expr NL
    ListOut   -> ListOut COMMA Item | Item
    Item      -> STRING | Var
    IdVar     -> IdVar COMMA Var | Var
    Var       -> ID
    Expr      -> Expr TIMES Fator  |  Fator
    Fator     -> INTNUM | ID   
```

