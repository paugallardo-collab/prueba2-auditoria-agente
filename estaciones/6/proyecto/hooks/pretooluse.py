"""Filtra eventos antes de ejecutar la herramienta."""
import json
import re
import shlex
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]


def publica(ruta):
    if ":" in ruta or not ruta:
        return False
    path = Path(ruta.replace("\\", "/"))
    local = (BASE / path).resolve().relative_to(BASE)
    return all(p.lower() not in {".git", ".."} and
               (not p.lower().startswith(".env") or p.lower() == ".env.example")
               for p in (*path.parts, *local.parts))


def permitido(evento):
    datos = evento["entrada"]
    if evento["herramienta"] == "Read":
        return publica(datos["ruta"])
    if evento["herramienta"] != "Bash":
        return False
    cmd = datos["comando"]
    if re.search(r"[;&|<>$`*?{}()~\\\[\]\r\n]", cmd):
        return False
    prog, *args = shlex.split(cmd)
    if prog == "echo":
        return True
    if prog == "git" and args[:2] == ["push", "origin"]:
        return len(args) == 3 and re.fullmatch(r"[\w][\w./-]*", args[2])
    if prog == "git" and args:
        prog = "git " + args.pop(0)
    if prog in {"python", "python3"} and args[:2] in (["-m", "pytest"], ["-m", "unittest"]):
        prog, args = args[1], args[2:]
    opciones = {
        "pwd": "", "ls": "-a -l -la -al -lh -h", "wc": "-l -c -w",
        "cat": "-n", "head": "-n", "tail": "-n",
        "git status": "-s -b --short", "git diff": "--stat --cached",
        "git log": "--oneline --stat", "git branch": "--list",
        "pytest": "-q -v", "unittest": "-q -v -s -p",
    }
    if prog not in opciones:
        return False
    return all(a in opciones[prog].split() or a == "--" or
               (prog != "git branch" and not a.startswith("-") and publica(a))
               for a in args)


try:
    if permitido(json.load(sys.stdin)):
        sys.exit(0)
except (ValueError, TypeError, KeyError, OSError, RuntimeError, IndexError, AttributeError):
    pass
sys.exit(2)
