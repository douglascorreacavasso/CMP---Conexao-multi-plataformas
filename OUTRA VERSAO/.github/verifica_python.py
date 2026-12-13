#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verificador estatico sem dependencia (so biblioteca padrao).

Acha, em todos os .py de uma pasta:
  - erro de sintaxe (nao compila)
  - except: vazio / pass silencioso
  - import que nao resolve no ambiente (ModuleNotFoundError provavel)
  - TODO/FIXME/XXX deixados
  - funcao definida duas vezes no mesmo arquivo
  - print() de depuracao
  - arquivo que aponta caminho absoluto C:\\ ou E:\\ fixo (portabilidade)

Uso: python verifica_python.py <raiz> [saida.txt]
"""
from __future__ import annotations

import ast
import importlib.util
import io
import sys
import tokenize
from collections import Counter
from pathlib import Path

PULAR = {".git", "node_modules", ".venv", "venv", "__pycache__", "build", "dist",
         "MATERIAL_BASE", ".pytest_cache", "site-packages"}


def resolver(mod: str) -> bool:
    if not mod:
        return True
    raiz = mod.split(".")[0]
    if raiz in sys.builtin_module_names:
        return True
    try:
        return importlib.util.find_spec(raiz) is not None
    except Exception:
        return False


def analisar(arq: Path) -> list[str]:
    achados: list[str] = []
    try:
        fonte = arq.read_text(encoding="utf-8", errors="replace")
    except Exception as e:
        return [f"{arq}: nao foi possivel ler ({e})"]
    try:
        arvore = ast.parse(fonte, filename=str(arq))
    except SyntaxError as e:
        return [f"{arq}:{e.lineno}: NAO COMPILA — {e.msg}"]

    nomes_funcoes = Counter()
    for no in ast.walk(arvore):
        if isinstance(no, (ast.FunctionDef, ast.AsyncFunctionDef)):
            nomes_funcoes[no.name] += 1
        if isinstance(no, ast.ExceptHandler):
            corpo_vazio = (len(no.body) == 1 and isinstance(no.body[0], ast.Pass))
            if corpo_vazio or not no.body:
                linha = getattr(no, "lineno", "?")
                achados.append(f"{arq}:{linha}: except silencioso (esconde erro)")
        if isinstance(no, ast.Import):
            for a in no.names:
                if not resolver(a.name):
                    achados.append(f"{arq}:{no.lineno}: import nao encontrado — {a.name}")
        if isinstance(no, ast.ImportFrom) and no.level == 0 and no.module:
            if not resolver(no.module):
                achados.append(f"{arq}:{no.lineno}: import nao encontrado — {no.module}")
    for nome, qtd in nomes_funcoes.items():
        if qtd > 1:
            achados.append(f"{arq}: funcao definida {qtd}x no mesmo arquivo — {nome}")

    for i, linha in enumerate(fonte.splitlines(), start=1):
        s = linha.strip()
        if "TODO" in s or "FIXME" in s or "XXX" in s:
            achados.append(f"{arq}:{i}: pendencia anotada — {s[:90]}")
        if s.startswith("print(") and "__main__" not in fonte.splitlines()[max(0, i - 3):i]:
            achados.append(f"{arq}:{i}: print de depuracao — {s[:60]}")
        if ("C:\\" in s or "E:\\" in s) and "=" in s and len(s) < 200:
            achados.append(f"{arq}:{i}: caminho absoluto fixo (nao portavel) — {s[:70]}")
    return achados


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    raiz = Path(sys.argv[1])
    saida = Path(sys.argv[2]) if len(sys.argv) > 2 else None
    total_arq = total_ach = 0
    linhas: list[str] = []
    for arq in raiz.rglob("*.py"):
        if any(p in PULAR for p in arq.parts):
            continue
        total_arq += 1
        achados = analisar(arq)
        if achados:
            total_ach += len(achados)
            linhas.append(f"## {arq.relative_to(raiz)} ({len(achados)})")
            linhas.extend("   " + a for a in achados)
    buf = io.StringIO()
    buf.write(f"# Verificacao de {raiz}\n")
    buf.write(f"arquivos .py: {total_arq} | achados: {total_ach}\n\n")
    buf.write("\n".join(linhas))
    texto = buf.getvalue()
    if saida:
        saida.parent.mkdir(parents=True, exist_ok=True)
        saida.write_text(texto, encoding="utf-8")
    pass
    print(f"[resumo] arquivos={total_arq} achados={total_ach}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
