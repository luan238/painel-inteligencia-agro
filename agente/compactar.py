"""Compacta arquivos antigos (cópias de boletins e notícias brutas) em um .zip por mês.

O agente nunca relê esses arquivos; eles são só trilha de auditoria. Arquivos com mais
de N dias saem da pasta e entram em <pasta>/<AAAA-MM>.zip, o que deixa o repositório
mais leve para clonar e o painel continua igual. Nada é apagado sem estar no .zip.
"""
from __future__ import annotations

import re
import zipfile
from datetime import date, timedelta
from pathlib import Path

DATA_NO_NOME = re.compile(r"^(\d{4})-(\d{2})-(\d{2})")


def compactar_pasta(pasta: Path, hoje: date, dias: int = 30) -> int:
    """Move para zips mensais os arquivos (em qualquer subpasta) cuja data no nome é antiga."""
    if not pasta.exists():
        return 0
    limite = hoje - timedelta(days=dias)
    movidos = 0
    for arq in sorted(p for p in pasta.rglob("*") if p.is_file() and p.suffix != ".zip"):
        m = DATA_NO_NOME.match(arq.name)
        if not m:
            continue
        try:
            dia = date(int(m[1]), int(m[2]), int(m[3]))
        except ValueError:
            continue
        if dia >= limite:
            continue
        destino = pasta / f"{dia:%Y-%m}.zip"
        nome = arq.name
        with zipfile.ZipFile(destino, "a", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            if nome not in z.namelist():
                z.write(arq, nome)
            ok = z.getinfo(nome).file_size == arq.stat().st_size
        if ok:
            arq.unlink()
            movidos += 1
    for sub in sorted((p for p in pasta.rglob("*") if p.is_dir()), key=lambda p: len(p.parts), reverse=True):
        if not any(sub.iterdir()):
            sub.rmdir()                            # pastas de mês que ficaram vazias
    return movidos
