"""Faz commit e push de um arquivo só se ele mudou (funciona em Windows, Mac e Linux).

Uso: python scripts/salvar_no_git.py data/conab.json "Conab: preços semanais"
"""
import subprocess
import sys


def git(*args, ok=False):
    r = subprocess.run(["git", *args])
    if r.returncode and not ok:
        sys.exit(r.returncode)
    return r.returncode


arquivo, mensagem = sys.argv[1], sys.argv[2]
git("config", "user.name", "agro-intel-bot")
git("config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com")
git("add", arquivo)
if git("diff", "--cached", "--quiet", ok=True) == 0:
    print("Nada novo para salvar")
    sys.exit(0)
git("commit", "-m", mensagem)
git("pull", "--rebase", "-X", "theirs")
git("push")
