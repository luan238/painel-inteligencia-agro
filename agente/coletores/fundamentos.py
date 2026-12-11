"""Dados oficiais de fundamentos, gratuitos, entregues ao boletim como "notícias de dados".

Cada função devolve itens `Noticia` com os números já escritos no resumo, para que a
IA possa citá-los e o verificador encontre esses números no material entregue.

* USDA FAS (api.fas.usda.gov) — PSD (oferta e demanda) e Export Sales semanais, com
  a fatia da China. Chave gratuita do api.data.gov no secret USDA_FAS_API_KEY
  (enviada no cabeçalho X-Api-Key, nunca na URL). Sem chave, a etapa é pulada.
* MET Norway — chuva prevista para os próximos 7 dias nas regiões produtoras (sem
  chave; o robots.txt da API do Open-Meteo proíbe robôs).
* MAGyP (Argentina) — estimativas oficiais de safra, dados abertos (CKAN). O CSV é
  grande e muda pouco, então o resumo fica em cache e é renovado a cada N dias.
* Conab — os sites gov.br não respondem aos servidores do GitHub; um runner no
  computador do usuário grava data/conab.json (python -m agente conab) e aqui só
  lemos esse arquivo.
"""
from __future__ import annotations

import csv
import io
import json
import os
import re
import time
from datetime import datetime, timedelta
from pathlib import Path

from ..numeros import fmt, normalizar
from ..rede import Cliente, ErroColeta
from .noticias import Noticia

FONTE_USDA = "USDA FAS (API)"
FONTE_CLIMA = "MET Norway (previsão)"
FONTE_ARG = "MAGyP Argentina (dados abertos)"
FONTE_CONAB = "Conab (preços semanais)"
FONTES = (FONTE_USDA, FONTE_CLIMA, FONTE_ARG, FONTE_CONAB)

USDA_API = "https://api.fas.usda.gov/api"
PSD_ATRIBUTOS = {28: "produção", 57: "importação", 88: "exportação", 125: "consumo", 176: "estoque final"}
CHINA_ESR = "5700"
PAISES_PSD = {"US": "EUA", "BR": "Brasil", "AR": "Argentina", "CH": "China"}


def _mil_t(valor_mil_t: float) -> str:
    """PSD vem em mil toneladas: 169000 -> '169,0 mi t'."""
    return f"{fmt(valor_mil_t / 1000, 1)} mi t"


def _t(valor_t: float) -> str:
    """Export Sales vem em toneladas: 1234567 -> '1.234,6 mil t'."""
    return f"{fmt(valor_t / 1000, 1)} mil t"


def _noticia(titulo, url, fonte, regiao, quando: datetime, resumo) -> Noticia:
    return Noticia(titulo=titulo, url=url, fonte=fonte, regiao=regiao, idioma="pt",
                   publicado_em=quando.isoformat(), resumo=resumo)


# ------------------------------------------------------------------ USDA FAS
def _usda(cliente: Cliente, chave: str, caminho: str):
    return cliente.obter(f"{USDA_API}{caminho}", ignorar_robots=True,
                         cabecalhos={"X-Api-Key": chave, "Accept": "application/json"}).json()


def _ano_psd(hoje) -> int:
    return hoje.year if hoje.month >= 5 else hoje.year - 1


def usda_psd(cliente: Cliente, cfg: dict, chave: str, agora: datetime) -> list[Noticia]:
    itens = []
    for produto, codigo in cfg.get("produtos", {}).items():
        dados, ano = [], _ano_psd(agora.date())
        for a in (ano, ano - 1):
            try:
                dados = _usda(cliente, chave, f"/psd/commodity/{codigo}/country/all/year/{a}") or []
            except (ErroColeta, ValueError):
                dados = []
            if dados:
                ano = a
                break
        if not dados:
            continue
        valores: dict[tuple, float] = {}
        for r in dados:
            valores[(str(r.get("countryCode", "")).upper(), int(r.get("attributeId", 0)))] = float(r.get("value") or 0)
        partes = []
        for cc, nome in PAISES_PSD.items():
            prod, exp, imp = valores.get((cc, 28)), valores.get((cc, 88)), valores.get((cc, 57))
            if not prod and not imp:
                continue
            txt = f"{nome}: produção {_mil_t(prod or 0)}"
            if cc == "CH" and imp:
                txt += f", importação {_mil_t(imp)}"
            elif exp:
                txt += f", exportação {_mil_t(exp)}"
            partes.append(txt)
        mundo_prod = sum(v for (cc, at), v in valores.items() if at == 28)
        mundo_est = sum(v for (cc, at), v in valores.items() if at == 176)
        if not partes:
            continue
        resumo = (f"Estimativa oficial do USDA (PSD) para {produto} na safra {ano}/{str(ano + 1)[-2:]}. "
                  + "; ".join(partes) + "."
                  + (f" Mundo: produção {_mil_t(mundo_prod)}, estoque final {_mil_t(mundo_est)}." if mundo_prod else ""))
        itens.append(_noticia(f"USDA: oferta e demanda de {produto} ({ano}/{str(ano + 1)[-2:]}) — EUA, Brasil, Argentina e China",
                              f"https://apps.fas.usda.gov/psdonline/app/index.html?produto={codigo}",
                              FONTE_USDA, "Internacional", agora, resumo))
    return itens


def usda_vendas(cliente: Cliente, cfg: dict, chave: str, agora: datetime) -> list[Noticia]:
    itens = []
    for produto, codigo in cfg.get("esr", {}).items():
        melhor, semana = [], ""
        for ano in (agora.year + 1, agora.year):
            try:
                dados = _usda(cliente, chave, f"/esr/exports/commodityCode/{codigo}/allCountries/marketYear/{ano}") or []
            except (ErroColeta, ValueError):
                continue
            ult = max((str(r.get("weekEndingDate", ""))[:10] for r in dados), default="")
            if ult > semana:
                melhor, semana = dados, ult
        if not melhor:
            continue
        da_semana = [r for r in melhor if str(r.get("weekEndingDate", ""))[:10] == semana]
        soma = lambda campo, rs: sum(float(r.get(campo) or 0) for r in rs)
        china = [r for r in da_semana if str(r.get("countryCode")) == CHINA_ESR]
        try:
            dia = datetime.fromisoformat(semana).strftime("%d/%m/%Y")
        except ValueError:
            dia = semana
        resumo = (f"Export Sales do USDA, semana encerrada em {dia}, {produto} dos EUA: "
                  f"vendas líquidas da safra atual {_t(soma('currentMYNetSales', da_semana))}, "
                  f"embarques {_t(soma('weeklyExports', da_semana))}, "
                  f"compromissos acumulados {_t(soma('currentMYTotalCommitment', da_semana))}. "
                  f"China: vendas líquidas {_t(soma('currentMYNetSales', china))}, "
                  f"embarques {_t(soma('weeklyExports', china))}, "
                  f"compromissos {_t(soma('currentMYTotalCommitment', china))}.")
        itens.append(_noticia(f"USDA Export Sales: {produto} dos EUA, semana até {dia} (China incluída)",
                              f"https://apps.fas.usda.gov/export-sales/esrd1.html?produto={codigo}",
                              FONTE_USDA, "Internacional", agora, resumo))
    return itens


# ------------------------------------------------------------------ clima
# MET Norway (api.met.no): previsão global gratuita, e o robots.txt libera robôs.
# (o robots.txt da API do Open-Meteo proíbe robôs; o painel continua usando o Open-Meteo no navegador)
MET_URL = "https://api.met.no/weatherapi/locationforecast/2.0/compact?lat={lat:.4f}&lon={lon:.4f}"


def resumir_previsao(dados: dict, dias: int = 7) -> tuple[float, float | None]:
    """Soma a chuva prevista (mm) e a máxima de temperatura nos próximos `dias`."""
    serie = dados.get("properties", {}).get("timeseries", [])
    if not serie:
        raise ValueError("previsão vazia")
    inicio = datetime.fromisoformat(serie[0]["time"].replace("Z", "+00:00"))
    fim = inicio + timedelta(days=dias)
    chuva, coberto, tmax = 0.0, inicio, None
    for item in serie:
        t = datetime.fromisoformat(item["time"].replace("Z", "+00:00"))
        if t >= fim:
            break
        d = item.get("data", {})
        temp = d.get("instant", {}).get("details", {}).get("air_temperature")
        if temp is not None:
            tmax = temp if tmax is None else max(tmax, temp)
        if t < coberto:
            continue
        for chave, horas in (("next_6_hours", 6), ("next_1_hours", 1)):
            mm = d.get(chave, {}).get("details", {}).get("precipitation_amount")
            if mm is not None:
                chuva += mm
                coberto = t + timedelta(hours=horas)
                break
    return chuva, tmax


def clima(cliente: Cliente, cfg: dict, agora: datetime) -> list[Noticia]:
    partes = []
    for nome, (lat, lon) in cfg.get("regioes", {}).items():
        try:
            chuva, tmax = resumir_previsao(cliente.obter(MET_URL.format(lat=lat, lon=lon)).json())
        except (ErroColeta, ValueError, KeyError):
            continue
        partes.append(f"{nome}: previsão de {fmt(chuva, 0)} mm em 7 dias"
                      + (f", máxima de até {fmt(tmax, 0)} °C" if tmax is not None else ""))
    if not partes:
        if cfg.get("regioes"):
            raise ErroColeta("nenhuma região respondeu na previsão do MET Norway")
        return []
    resumo = ("Chuva prevista para os próximos 7 dias nas regiões produtoras de soja e milho "
              "(MET Norway, modelo global): " + "; ".join(partes) + ".")
    return [_noticia("Clima nas regiões produtoras de soja e milho: chuva prevista para 7 dias",
                     "https://www.yr.no/en", FONTE_CLIMA, "Internacional", agora, resumo)]


# ------------------------------------------------------------------ Argentina (MAGyP)
ARG_PAGINA = "https://datos.magyp.gob.ar/dataset/estimaciones-agricolas"   # o robots.txt proíbe /api/
ARG_CULTIVOS = {"soja": "soja", "maiz": "milho", "trigo": "trigo", "girasol": "girassol", "sorgo": "sorgo"}


def resumir_csv_argentina(texto: str) -> dict:
    """Soma a produção nacional por cultivo e campanha (as linhas são por departamento)."""
    leitor = csv.DictReader(io.StringIO(texto.lstrip("\ufeff")))
    soma: dict[tuple, dict] = {}          # (cultivo, campanha, é_total) -> somas
    for linha in leitor:
        cultivo = normalizar(linha.get("cultivo", ""))
        chave = next((k for k in ARG_CULTIVOS if cultivo.startswith(k)), None)
        if not chave:
            continue
        camp = (linha.get("campania") or "").strip()
        total = cultivo == chave or "total" in cultivo     # "soja 1ra"/"soja 2da" são partes
        reg = soma.setdefault((chave, camp, total), {"producao_t": 0.0, "area_ha": 0.0})
        for campo, destino in (("produccion_tm", "producao_t"), ("superficie_sembrada_ha", "area_ha")):
            try:
                reg[destino] += float((linha.get(campo) or "0").replace(",", ".") or 0)
            except ValueError:
                pass
    escolhido: dict[tuple, dict] = {}
    for (chave, camp, total), v in soma.items():
        if total or (chave, camp, True) not in soma:      # usa o total; sem total, soma as partes
            escolhido[(chave, camp)] = v
    saida: dict[str, list] = {}
    for (chave, camp), v in escolhido.items():
        saida.setdefault(chave, []).append({"campanha": camp, **v})
    for chave in saida:
        saida[chave] = sorted(saida[chave], key=lambda x: x["campanha"])[-2:]
    return saida


def argentina(cliente: Cliente, cfg: dict, raiz: Path, agora: datetime) -> list[Noticia]:
    cache = raiz / cfg.get("cache", "data/argentina_estimativas.json")
    dados = json.loads(cache.read_text(encoding="utf-8")) if cache.exists() else {}
    velho = True
    if dados.get("atualizado_em"):
        velho = agora - datetime.fromisoformat(dados["atualizado_em"]) > timedelta(days=cfg.get("atualizar_dias", 7))
    erro = ""
    if velho:
        try:
            html = cliente.obter(ARG_PAGINA).texto
            time.sleep(cfg.get("pausa_s", 10))     # Crawl-Delay: 10 no robots.txt do MAGyP
            rid = re.escape(cfg.get("recurso_id", ""))
            achado = re.search(r'href="(https://datos\.magyp\.gob\.ar/dataset/[^"]*/resource/' + rid
                               + r'/download/[^"]+\.csv)"', html)
            rec = {"url": achado.group(1), "last_modified": achado.group(1).rsplit("/", 1)[-1]} if achado else None
            if not rec:
                erro = "link do CSV não encontrado na página do conjunto de dados"
            else:
                resumo = resumir_csv_argentina(cliente.obter(rec["url"]).texto)
                if resumo:
                    dados = {"atualizado_em": agora.isoformat(), "fonte_atualizada": rec.get("last_modified", ""),
                             "cultivos": resumo}
                    cache.parent.mkdir(parents=True, exist_ok=True)
                    cache.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
        except (ErroColeta, ValueError, KeyError) as e:
            erro = str(e)                          # segue com o cache anterior, se houver
    cultivos = dados.get("cultivos") or {}
    if not cultivos and erro:
        raise ErroColeta(erro)
    partes = []
    for chave, nome in ARG_CULTIVOS.items():
        serie = cultivos.get(chave) or []
        if not serie:
            continue
        ult = serie[-1]
        txt = f"{nome} {ult['campanha']}: {fmt(ult['producao_t'] / 1e6, 1)} mi t em {fmt(ult['area_ha'] / 1e6, 1)} mi ha"
        if len(serie) > 1 and serie[-2]["producao_t"]:
            txt += f" (safra anterior {fmt(serie[-2]['producao_t'] / 1e6, 1)} mi t)"
        partes.append(txt)
    if not partes:
        return []
    resumo = ("Estimativas oficiais de produção agrícola da Argentina (MAGyP, dados abertos, soma nacional): "
              + "; ".join(partes) + ".")
    return [_noticia("Argentina: estimativas oficiais de safra de soja, milho e trigo (MAGyP)",
                     "https://datos.magyp.gob.ar/dataset/estimaciones-agricolas", FONTE_ARG, "Argentina", agora, resumo)]


# ------------------------------------------------------------------ Conab
CONAB_URL = "https://portaldeinformacoes.conab.gov.br/downloads/arquivos/PrecosSemanalUF.txt"


def resumir_conab(texto: str, ufs: list[str], produtos: list[str]) -> list[dict]:
    """Lê o arquivo de preços semanais por UF (separado por ';') e guarda o último preço
    ao produtor de cada produto/UF, em R$/saca de 60 kg."""
    linhas = [l for l in texto.lstrip("﻿").splitlines() if l.strip()]
    if not linhas:
        return []
    sep = ";" if linhas[0].count(";") >= linhas[0].count("\t") else "\t"
    cab = [normalizar(c) for c in linhas[0].split(sep)]
    achar = lambda *chaves: next((i for i, c in enumerate(cab) if all(k in c for k in chaves)), None)
    i_prod, i_uf, i_nivel = achar("produto"), achar("uf"), achar("nivel")
    i_valor = achar("valor", "kg") if achar("valor", "kg") is not None else achar("valor")
    i_data = achar("data") if achar("data") is not None else achar("semana")
    if None in (i_prod, i_uf, i_valor, i_data):
        return []
    ultimos: dict[tuple, dict] = {}
    for linha in linhas[1:]:
        c = linha.split(sep)
        if len(c) <= max(i_prod, i_uf, i_valor, i_data):
            continue
        prod, uf = normalizar(c[i_prod]), c[i_uf].strip().upper()
        nome = next((p for p in produtos if normalizar(p) in prod), None)
        if not nome or uf not in ufs:
            continue
        if i_nivel is not None and "produtor" not in normalizar(c[i_nivel]):
            continue
        datas = re.findall(r"(\d{2})/(\d{2})/(\d{4})|(\d{4})-(\d{2})-(\d{2})", c[i_data])
        if not datas:
            continue
        d = datas[-1]
        iso = f"{d[2]}-{d[1]}-{d[0]}" if d[0] else f"{d[3]}-{d[4]}-{d[5]}"
        try:
            valor = float(c[i_valor].strip().replace(".", "").replace(",", ".")) if "," in c[i_valor] \
                else float(c[i_valor])
        except ValueError:
            continue
        por_saca = valor * 60 if valor < 20 else valor          # valor por kg -> saca de 60 kg
        chave = (nome, uf)
        if chave not in ultimos or iso > ultimos[chave]["data"]:
            ultimos[chave] = {"produto": nome, "uf": uf, "data": iso, "r_saca": round(por_saca, 2)}
    return sorted(ultimos.values(), key=lambda x: (x["produto"], x["uf"]))


def baixar_conab(cfg: dict, raiz: Path, cliente: Cliente | None = None, agora: datetime | None = None) -> int:
    """Comando `python -m agente conab` (roda no runner do computador do usuário)."""
    cliente = cliente or Cliente({})
    agora = agora or datetime.now().astimezone()
    try:
        texto = cliente.obter(cfg.get("url", CONAB_URL)).texto
    except ErroColeta as e:
        print(f"✖ Conab: {e}")
        return 1
    precos = resumir_conab(texto, cfg.get("ufs", ["MT", "PR", "GO", "RS", "MS"]), cfg.get("produtos", ["soja", "milho"]))
    if not precos:
        print("✖ Conab: arquivo sem as colunas esperadas (o formato pode ter mudado)")
        return 1
    destino = raiz / cfg.get("arquivo", "data/conab.json")
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps({"atualizado_em": agora.isoformat(), "precos": precos}, ensure_ascii=False, indent=1),
                       encoding="utf-8")
    print(f"✔ Conab: {len(precos)} preços gravados em {destino.relative_to(raiz)}")
    return 0


def conab(cfg: dict, raiz: Path, agora: datetime) -> list[Noticia]:
    arq = raiz / cfg.get("arquivo", "data/conab.json")
    if not arq.exists():
        return []
    dados = json.loads(arq.read_text(encoding="utf-8"))
    if agora - datetime.fromisoformat(dados["atualizado_em"]) > timedelta(days=cfg.get("validade_dias", 10)):
        return []                                  # arquivo velho: o runner local não rodou
    por_prod: dict[str, list] = {}
    for p in dados.get("precos", []):
        dia = datetime.fromisoformat(p["data"]).strftime("%d/%m")
        por_prod.setdefault(p["produto"], []).append(f"{p['uf']} R$ {fmt(p['r_saca'])}/sc ({dia})")
    if not por_prod:
        return []
    resumo = ("Preços médios semanais recebidos pelo produtor, por estado, segundo a Conab: "
              + "; ".join(f"{prod}: " + ", ".join(v) for prod, v in por_prod.items()) + ".")
    return [_noticia("Conab: preços semanais de soja e milho ao produtor por estado",
                     "https://portaldeinformacoes.conab.gov.br/precos-agropecuarios.html", FONTE_CONAB, "Brasil",
                     datetime.fromisoformat(dados["atualizado_em"]), resumo)]


# ------------------------------------------------------------------ tudo junto
def coletar(cliente: Cliente, cfg: dict, raiz: Path, agora: datetime, env=None, log=print) -> tuple[list, list]:
    """Devolve (itens, status). Cada parte falha sozinha, sem derrubar o boletim."""
    env = os.environ if env is None else env
    itens, status = [], []
    chave = env.get(cfg.get("usda", {}).get("chave_env", "USDA_FAS_API_KEY"), "")
    etapas = [
        ("USDA PSD", FONTE_USDA, lambda: usda_psd(cliente, cfg["usda"], chave, agora) if chave else None),
        ("USDA Export Sales", FONTE_USDA, lambda: usda_vendas(cliente, cfg["usda"], chave, agora) if chave else None),
        ("Clima", FONTE_CLIMA, lambda: clima(cliente, cfg["clima"], agora)),
        ("Argentina", FONTE_ARG, lambda: argentina(cliente, cfg.get("argentina", {}), raiz, agora)),
        ("Conab", FONTE_CONAB, lambda: conab(cfg.get("conab", {}), raiz, agora)),
    ]
    for nome, fonte, func in etapas:
        chave_cfg = {"USDA PSD": "usda", "USDA Export Sales": "usda", "Clima": "clima", "Argentina": "argentina",
                     "Conab": "conab"}[nome]
        if chave_cfg not in cfg:
            continue
        try:
            novos = func()
        except (ErroColeta, ValueError, KeyError, TypeError) as e:
            status.append({"etapa": nome, "fonte": fonte, "status": "falha", "mensagem": str(e)[:160]})
            log(f"  dados     falha     {nome:<34} {str(e)[:60]}")
            continue
        if novos is None:
            status.append({"etapa": nome, "fonte": fonte, "status": "sem_chave",
                           "mensagem": "secret USDA_FAS_API_KEY não configurado"})
            continue
        itens += novos
        status.append({"etapa": nome, "fonte": fonte, "status": "ok" if novos else "sem_itens", "itens": len(novos)})
        log(f"  dados     {'ok' if novos else 'sem_itens':<9} {nome:<34} {len(novos):>3} item(ns)")
    return itens, status
