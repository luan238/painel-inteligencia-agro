# Checagem de fontes — 07/12/2026 09:44

## Cotações

| Indicador | Fonte | Status | Detalhe |
|---|---|---|---|
| dolar_ptax | Banco Central do Brasil | ✅ ok | 39 valor(es); último 5.6934 em 04/12/2026 · PTAX venda — boletim de fechamento 04/12/2026 13:09 (API olinda.bcb.gov.br) |
| dolar_ptax | AwesomeAPI (checagem cruzada) | ❌ erro | HTTP 429 em https://economia.awesomeapi.com.br/json/last/USD-BRL |
| dolar_ptax | Yahoo Finance (checagem) | ⏸️ inativa | fonte desativada na configuração |
| dolar_futuro_b3 | B3 Agro | ✅ ok | 1 valor(es); último 5718.422 em 04/12/2026 · DOLF27 · preço de ajuste (boletim oficial da B3) |
| selic_meta | Banco Central do Brasil | ✅ ok | 61 valor(es); último 13.75 em 07/12/2026 · SGS série 432 (API api.bcb.gov.br) |
| petroleo_wti | FRED (Fed de St. Louis) | ✅ ok | 59 valor(es); último 86.72 em 01/12/2026 · CSV DCOILWTICO |
| petroleo_wti | EIA (governo dos EUA) | ⏸️ inativa | opcional — defina o secret EIA_API_KEY no GitHub para ativar |
| petroleo_brent | FRED (Fed de St. Louis) | ✅ ok | 60 valor(es); último 98.28 em 01/12/2026 · CSV DCOILBRENTEU |
| petroleo_brent | EIA (governo dos EUA) | ⏸️ inativa | opcional — defina o secret EIA_API_KEY no GitHub para ativar |
| soja_cbot | BCR – Bolsa de Comercio de Rosario | ✅ ok | 1 valor(es); último 12.580365 em 04/12/2026 · tabela 'Precios Chicago/Kansas / Cotizaciones Internacionales / Home' · linha 'Ene-27' · coluna 'nº 8, pela posiçã |
| farelo_cbot | BCR – Bolsa de Comercio de Rosario | ✅ ok | 1 valor(es); último 355.797855 em 04/12/2026 · tabela 'Precios Chicago/Kansas / Cotizaciones Internacionales / Home' · linha 'Dic-26' · coluna 'nº 12, pela posi |
| oleo_soja_cbot | BCR – Bolsa de Comercio de Rosario | ✅ ok | 1 valor(es); último 59.28901 em 04/12/2026 · tabela 'Precios Chicago/Kansas / Cotizaciones Internacionales / Home' · linha 'Dic-26' · coluna 'nº 10, pela posiçã |
| soja_paranagua | Canal Rural | ✅ ok | 1 valor(es); último 168.0 em 04/12/2026 · regex 'Paranagu[aá]\s+PR\s+[^$]{0,40}?R\$\s*([\' |
| soja_parana | Canal Rural | ✅ ok | 1 valor(es); último 157.0 em 04/12/2026 · regex 'Cascavel\s+PR\s+[^$]{0,40}?R\$\s*([\d.]+' |
| soja_uberlandia | Agrolink | ✅ ok | 1 valor(es); último 154.5 em 07/12/2026 · tabela '' · linha 'Soja em Grão Sc 60Kg' · coluna 'Preço (R$)' |
| soja_b3 | B3 Agro | ✅ ok | 1 valor(es); último 27.7337 em 04/12/2026 · SJCF27 · preço de ajuste (boletim oficial da B3) |
| soja_rosario | BCR – Bolsa de Comercio de Rosario | ✅ ok | 1 valor(es); último 575000.0 em 03/12/2026 · tabela 'Precios Cámara Arbitral de Cereales de Rosario* / Cotizacion' · linha 'Soja' · coluna '03/12/2026' |
| milho_cbot | BCR – Bolsa de Comercio de Rosario | ✅ ok | 1 valor(es); último 4.444956 em 04/12/2026 · tabela 'Precios Chicago/Kansas / Cotizaciones Internacionales / Home' · linha 'Dic-26' · coluna 'nº 6, pela posição |
| milho_campinas | Canal Rural | ✅ ok | 1 valor(es); último 67.0 em 04/12/2026 · regex 'Campinas\s+SP\s+[^$]{0,40}?R\$\s*([\d.]+' |
| milho_b3 | B3 Agro | ✅ ok | 1 valor(es); último 69.14 em 04/12/2026 · CCMF27 · preço de ajuste (boletim oficial da B3) |
| milho_b3_2 | B3 Agro | ✅ ok | 1 valor(es); último 73.12 em 04/12/2026 · CCMH27 · preço de ajuste (boletim oficial da B3) |
| trigo_cbot | BCR – Bolsa de Comercio de Rosario | ✅ ok | 1 valor(es); último 5.575095 em 04/12/2026 · tabela 'Precios Chicago/Kansas / Cotizaciones Internacionales / Home' · linha 'Dic-26' · coluna 'nº 2, pela posição |
| trigo_parana | Canal Rural | ✅ ok | 1 valor(es); último 1560.0 em 04/12/2026 · regex 'Ponta Grossa\s+PR\s+[^$]{0,40}?R\$\s*([\' |
| trigo_rs | Canal Rural | ✅ ok | 1 valor(es); último 1480.0 em 04/12/2026 · regex 'Porto Alegre\s+RS\s+[^$]{0,40}?R\$\s*([\' |
| algodao_cepea | Canal Rural | ✅ ok | 1 valor(es); último 417.0 em 04/12/2026 · regex 'Rondon[oó]polis\s+MT\s+[^$]{0,40}?R\$\s*' · convertido de R$/lb (×100) |
| caroco_algodao_mt | Agrolink | ✅ ok | 1 valor(es); último 715.91 em 04/12/2026 · tabela '' · linha 'Cuiabá (MT)' · coluna 'Preço (R$)' |
| caroco_algodao_ba | Agrolink | ✅ ok | 1 valor(es); último 953.33 em 07/12/2026 · tabela '' · linha 'Barreiras (BA)' · coluna 'Preço (R$)' |
| cafe_arabica_b3 | B3 Agro | ✅ ok | 1 valor(es); último 326.15 em 04/12/2026 · ICFZ26 · preço de ajuste (boletim oficial da B3) |
| cafe_conilon_b3 | B3 Agro | ✅ ok | 1 valor(es); último 879.18 em 04/12/2026 · CNLF27 · preço de ajuste (boletim oficial da B3) |
| cafe_arabica_cepea | Canal Rural | ✅ ok | 1 valor(es); último 1790.0 em 04/12/2026 · regex 'Sul de Minas\s+MG\s+[^$]{0,40}?R\$\s*([\' |
| cafe_manhuacu | Agrolink | ✅ ok | 1 valor(es); último 1665.0 em 07/12/2026 · tabela '' · linha 'Manhuaçu (MG)' · coluna 'Preço (R$)' |
| boi_gordo_cepea | Canal Rural | ✅ ok | 1 valor(es); último 400.0 em 04/12/2026 · regex 'S[aã]o Paulo\s+SP\s+arroba\s+R\$\s*([\d.' |
| boi_b3 | B3 Agro | ✅ ok | 1 valor(es); último 399.1 em 04/12/2026 · BGIZ26 · preço de ajuste (boletim oficial da B3) |

## Notícias

| Fonte | Região | Status | Modo | Na janela | Lidos | Feed / mensagem |
|---|---|---|---|---|---|---|
| Farmnews | Brasil | ✅ ok | rss | 4 | 7 | https://www.farmnews.com.br/feed/ |
| AgFeed | Brasil | ✅ ok | rss | 8 | 10 | https://agfeed.com.br/feed/ |
| Canal Rural | Brasil | ✅ ok | rss | 10 | 10 | https://www.canalrural.com.br/feed/ |
| Globo Rural | Brasil | ✅ ok | rss | 30 | 30 | https://globorural.globo.com/rss/globorural |
| Agrolink | Brasil | ✅ ok | rss | 30 | 30 | https://www.agrolink.com.br/rss/noticias.rss |
| Money Times Agro | Brasil | ✅ ok | rss | 10 | 10 | https://www.moneytimes.com.br/feed/ |
| Infobae Campo | Argentina | ✅ ok | pagina | 0 | 10 |  |
| Clarín Rural | Argentina | ✅ ok | rss | 10 | 10 | https://www.clarin.com/rss |
| Bichos de Campo | Argentina | ✅ ok | rss | 10 | 10 | https://bichosdecampo.com/feed/ |
| farmdoc daily (Univ. de Illinois) | Internacional | ✅ ok | rss | 1 | 10 | https://farmdocdaily.illinois.edu/feed |
| Brownfield Ag News | Internacional | ✅ ok | rss | 0 | 20 | https://www.brownfieldagnews.com/feed/ |
| Pro Farmer | Internacional | ✅ ok | pagina | 5 | 8 |  |
| World Grain | Internacional | ✅ ok | pagina | 2 | 10 |  |
| eFeedLink | China | ✅ ok | rss | 30 | 30 | https://www.efeedlink.com/rss.xml |

Legenda: ✅ ok · ❌ erro · 🚫 bloqueado pelo robots.txt do site · ⚠️ sem itens · ⏸️ desativada