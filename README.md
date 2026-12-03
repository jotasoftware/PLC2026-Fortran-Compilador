# Compilador de Fortran 77 para a EWVM

Projeto de Processamento de Linguagens 2026.

## Instalacao

```
pip install ply
```

## Utilizacao

```
python src/fortran_compiler.py [-o saida.vm] [--ir] [-O] programa.f
```

## Estrutura

```
src/        codigo-fonte (lexico, sintatico, semantico, gerador, fortran_compiler)
tests/      programas Fortran (.f) e saidas (.vm)
doc/        relatorio tecnico e gramatica
```

## Testes

TODO
