"""Dados oficiais (USDA, Open-Meteo, Argentina, Conab) com internet simulada."""
import json
from datetime import datetime
from zoneinfo import ZoneInfo

from agente import rede
from agente.coletores import fundamentos as f
from agente.rede import Cliente, Resposta

AGORA = datetime(2026, 12, 11, 10, 0, tzinfo=ZoneInfo("America/Sao_Paulo"))
CFG = {
    "usda": {"produtos": {"soja": "2222000"}, "esr": {"soja": "801"}},
    "clima": {"regioes": {"Sorriso (MT)": [-12.55, -55.72], "Des Moines": [41.59, -93.62]}},
    "argentina": {"cache": "data/arg.json", "recurso_id": "r1", "pausa_s": 0},
    "conab": {"arquivo": "data/conab.json"},
}
CSV_ARG = ("cultivo,anio,campania,provincia,superficie_sembrada_ha,produccion_tm\n"
           "Soja total,2025,2024/25,BA,1000000,3000000\nSoja total,2025,2024/25,CBA,1000000,4000000\n"
           "Soja 1ra,2025,2024/25,BA,600000,2000000\nSoja total,2026,2025/26,BA,2100000,7500000\n"
           "Maíz,2026,2025/26,BA,3000000,15000000\n")
CONAB = ("produto;classificao_produto;uf;nivel_comercializacao;data_inicial_final_semana;valor_produto_kg\n"
         "SOJA;EM GRAOS;MT;PRODUTOR;01/12/2026 - 05/12/2026;2,10\n"
         "SOJA;EM GRAOS;MT;PRODUTOR;24/11/2026 - 28/11/2026;2,00\n"
         "SOJA;EM GRAOS;MT;ATACADO;01/12/2026 - 05/12/2026;2,40\n"
         "MILHO;EM GRAOS;PR;PRODUTOR;01/12/2026 - 05/12/2026;1,05\n"
         "FEIJAO;CARIOCA;PR;PRODUTOR;01/12/2026 - 05/12/2026;5,00\n")


class Web:
    def __init__(self):
        self.cabecalhos = {}

    def __call__(self, url, metodo, dados, headers):
        self.cabecalhos[url] = headers
        j = lambda o: Resposta(url, 200, json.dumps(o).encode(), encoding="utf-8")
        if url.endswith("/robots.txt"):
            return Resposta(url, 404, b"")
        if "/psd/commodity/2222000/country/all/year/2026" in url:
            return j([{"countryCode": "BR", "attributeId": 28, "value": 175000},
                      {"countryCode": "BR", "attributeId": 88, "value": 112000},
                      {"countryCode": "CH", "attributeId": 28, "value": 20000},
                      {"countryCode": "CH", "attributeId": 57, "value": 112000},
                      {"countryCode": "BR", "attributeId": 176, "value": 30000}])
        if "/esr/exports/commodityCode/801/allCountries/marketYear/2027" in url:
            return j([{"countryCode": 5700, "weekEndingDate": "2026-12-03T00:00:00", "currentMYNetSales": 500000,
                       "weeklyExports": 900000, "currentMYTotalCommitment": 8000000},
                      {"countryCode": 1220, "weekEndingDate": "2026-12-03T00:00:00", "currentMYNetSales": 100000,
                       "weeklyExports": 100000, "currentMYTotalCommitment": 2000000},
                      {"countryCode": 5700, "weekEndingDate": "2026-11-26T00:00:00", "currentMYNetSales": 1,
                       "weeklyExports": 1, "currentMYTotalCommitment": 1}])
        if "/esr/" in url:
            return j([])
        if "api.met.no" in url:
            serie = [{"time": f"2026-12-11T{h:02d}:00:00Z", "data": {"instant": {"details": {"air_temperature": 30 + h / 10}},
                      "next_1_hours": {"details": {"precipitation_amount": 1.0}},
                      "next_6_hours": {"details": {"precipitation_amount": 9.0}}}} for h in range(0, 3)]
            serie += [{"time": f"2026-12-{d:02d}T{h:02d}:00:00Z", "data": {"instant": {"details": {"air_temperature": 28}},
                       "next_6_hours": {"details": {"precipitation_amount": 2.0}}}} for d in range(12, 20) for h in (0, 6, 12, 18)]
            return j({"properties": {"timeseries": serie}})
        if url == "https://datos.magyp.gob.ar/dataset/estimaciones-agricolas":
            return Resposta(url, 200, b'<a href="https://datos.magyp.gob.ar/dataset/abc/resource/r1/download/estimaciones-2026-03.csv">CSV</a>',
                            encoding="utf-8")
        if "/api/" in url and "magyp" in url:
            raise AssertionError("o robots.txt do MAGyP proíbe /api/")
        if url == "https://datos.magyp.gob.ar/dataset/abc/resource/r1/download/estimaciones-2026-03.csv":
            return Resposta(url, 200, CSV_ARG.encode(), encoding="utf-8")
        if url == f.CONAB_URL:
            return Resposta(url, 200, CONAB.encode("latin-1"), encoding="latin-1")
        return Resposta(url, 404, b"")


def _com_web():
    w = Web()
    rede.definir_transporte(w)
    return w


def test_usda_com_chave_no_cabecalho_e_china(tmp_path):
    w = _com_web()
    try:
        itens, status = f.coletar(Cliente({}), {"usda": CFG["usda"]}, tmp_path, AGORA, env={"USDA_FAS_API_KEY": "k"},
                                  log=lambda *_: None)
    finally:
        rede.definir_transporte(None)
    psd = next(n for n in itens if "oferta e demanda" in n.titulo)
    assert "Brasil: produção 175,0 mi t, exportação 112,0 mi t" in psd.resumo
    assert "China: produção 20,0 mi t, importação 112,0 mi t" in psd.resumo
    esr = next(n for n in itens if "Export Sales" in n.titulo)
    assert "03/12/2026" in esr.titulo and "vendas líquidas da safra atual 600,0 mil t" in esr.resumo
    assert "China: vendas líquidas 500,0 mil t" in esr.resumo
    usadas = [u for u in w.cabecalhos if "api.fas.usda.gov" in u]
    assert usadas and all("k" not in u.split("/api/")[1].split("/") for u in usadas)   # chave fora da URL
    assert all(w.cabecalhos[u].get("X-Api-Key") == "k" for u in usadas)


def test_sem_chave_usda_e_pulado(tmp_path):
    _com_web()
    try:
        itens, status = f.coletar(Cliente({}), {"usda": CFG["usda"]}, tmp_path, AGORA, env={}, log=lambda *_: None)
    finally:
        rede.definir_transporte(None)
    assert not [n for n in itens if n.fonte == f.FONTE_USDA]
    assert {s["status"] for s in status if s["fonte"] == f.FONTE_USDA} == {"sem_chave"}


def test_clima_argentina_e_conab(tmp_path):
    _com_web()
    try:
        assert f.baixar_conab(CFG["conab"], tmp_path, Cliente({}), AGORA) == 0
        itens, status = f.coletar(Cliente({}), {k: v for k, v in CFG.items() if k != "usda"}, tmp_path, AGORA,
                                  env={}, log=lambda *_: None)
    finally:
        rede.definir_transporte(None)
    clima = next(n for n in itens if n.fonte == f.FONTE_CLIMA)
    # 11/12 00h usa o bloco de 6 h (9 mm) e pula 01h/02h; de 12 a 17/12, 4 blocos de 2 mm por dia: 9 + 48 = 57
    assert "Sorriso (MT): previsão de 57 mm em 7 dias, máxima de até 30 °C" in clima.resumo
    arg = next(n for n in itens if n.fonte == f.FONTE_ARG)
    assert "soja 2025/26: 7,5 mi t em 2,1 mi ha (safra anterior 7,0 mi t)" in arg.resumo   # usa "soja total"
    assert "milho 2025/26: 15,0 mi t" in arg.resumo
    assert (tmp_path / "data/arg.json").exists()
    conab = next(n for n in itens if n.fonte == f.FONTE_CONAB)
    assert "soja: MT R$ 126,00/sc (05/12)" in conab.resumo          # semana mais recente, preço ao produtor
    assert "milho: PR R$ 63,00/sc" in conab.resumo and "FEIJAO" not in conab.resumo.upper()
    assert all(s["status"] == "ok" for s in status)


def test_conab_velho_nao_entra(tmp_path):
    (tmp_path / "data").mkdir()
    (tmp_path / "data/conab.json").write_text(json.dumps(
        {"atualizado_em": "2026-11-01T10:00:00-03:00", "precos": [{"produto": "soja", "uf": "MT", "data": "2026-10-30",
                                                                    "r_saca": 120.0}]}))
    assert f.conab(CFG["conab"], tmp_path, AGORA) == []


def test_falha_de_uma_parte_nao_derruba_as_outras(tmp_path):
    rede.definir_transporte(lambda url, m, d, h: Resposta(url, 503, b""))
    try:
        itens, status = f.coletar(Cliente({"tentativas": 0}), {k: v for k, v in CFG.items() if k != "usda"}, tmp_path,
                                  AGORA, env={}, log=lambda *_: None)
    finally:
        rede.definir_transporte(None)
    assert itens == []
    assert {s["etapa"]: s["status"] for s in status}["Clima"] == "falha"


def test_compactar_arquivos_antigos(tmp_path):
    import zipfile
    from datetime import date
    from agente.compactar import compactar_pasta
    pasta = tmp_path / "arquivo"
    (pasta / "2026/10").mkdir(parents=True)
    (pasta / "2026/12").mkdir(parents=True)
    (pasta / "2026/10/2026-10-05_0841_abertura.json").write_text("{}")
    (pasta / "2026/10/2026-10-05_0841_abertura.md").write_text("# x")
    (pasta / "2026/12/2026-12-10_0841_abertura.json").write_text("{}")
    assert compactar_pasta(pasta, date(2026, 12, 11), 30) == 2
    assert not (pasta / "2026/10").exists() and (pasta / "2026/12/2026-12-10_0841_abertura.json").exists()
    with zipfile.ZipFile(pasta / "2026-10.zip") as z:
        assert sorted(z.namelist()) == ["2026-10-05_0841_abertura.json", "2026-10-05_0841_abertura.md"]
    assert compactar_pasta(pasta, date(2026, 12, 11), 30) == 0
