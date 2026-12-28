# Checagem de fontes — 28/12/2026 19:48

## Cotações

| Indicador | Fonte | Status | Detalhe |
|---|---|---|---|
| dolar_ptax | Banco Central do Brasil | ✅ ok | 40 valor(es); último 5.6691 em 28/12/2026 · PTAX venda — boletim de fechamento 28/12/2026 13:04 (API olinda.bcb.gov.br) |
| dolar_ptax | AwesomeAPI (checagem cruzada) | ❌ erro | HTTP 429 em https://economia.awesomeapi.com.br/json/last/USD-BRL |
| dolar_ptax | Yahoo Finance (checagem) | ⏸️ inativa | fonte desativada na configuração |
| dolar_futuro_b3 | B3 Agro | ✅ ok | 1 valor(es); último 5678.621 em 28/12/2026 · DOLF27 · preço de ajuste (boletim oficial da B3) |
| selic_meta | Banco Central do Brasil | ✅ ok | 61 valor(es); último 13.75 em 28/12/2026 · SGS série 432 (API api.bcb.gov.br) |
| petroleo_wti | FRED (Fed de St. Louis) | ✅ ok | 59 valor(es); último 86.64 em 22/12/2026 · CSV DCOILWTICO |
| petroleo_wti | EIA (governo dos EUA) | ⏸️ inativa | opcional — defina o secret EIA_API_KEY no GitHub para ativar |
| petroleo_brent | FRED (Fed de St. Louis) | ✅ ok | 60 valor(es); último 93.05 em 22/12/2026 · CSV DCOILBRENTEU |
| petroleo_brent | EIA (governo dos EUA) | ⏸️ inativa | opcional — defina o secret EIA_API_KEY no GitHub para ativar |
| soja_cbot | BCR – Bolsa de Comercio de Rosario | ✅ ok | 1 valor(es); último 12.567846 em 28/12/2026 · tabela 'Precios Chicago/Kansas / Cotizaciones Internacionales / Home' · linha 'Ene-27' · coluna 'nº 8, pela posiçã |
| farelo_cbot | BCR – Bolsa de Comercio de Rosario | ✅ ok | 1 valor(es); último 334.097996 em 28/12/2026 · tabela 'Precios Chicago/Kansas / Cotizaciones Internacionales / Home' · linha 'Ene-27' · coluna 'nº 12, pela posi |
| oleo_soja_cbot | BCR – Bolsa de Comercio de Rosario | ✅ ok | 1 valor(es); último 58.088806 em 28/12/2026 · tabela 'Precios Chicago/Kansas / Cotizaciones Internacionales / Home' · linha 'Ene-27' · coluna 'nº 10, pela posiç |
| soja_paranagua | Canal Rural | ✅ ok | 1 valor(es); último 166.0 em 28/12/2026 · regex 'Paranagu[aá]\s+PR\s+[^$]{0,40}?R\$\s*([\' |
| soja_paranagua | CEPEA / ESALQ | ✅ ok | 1 valor(es); último 159.44 em 28/12/2026 · regex '\d{2}/\d{2}/\d{4}\s+([\d.]+,\d{2})' |
| soja_parana | Canal Rural | ✅ ok | 1 valor(es); último 155.0 em 28/12/2026 · regex 'Cascavel\s+PR\s+[^$]{0,40}?R\$\s*([\d.]+' |
| soja_uberlandia | Agrolink | ✅ ok | 1 valor(es); último 149.5 em 28/12/2026 · tabela '' · linha 'Soja em Grão Sc 60Kg' · coluna 'Preço (R$)' |
| soja_b3 | B3 Agro | ✅ ok | 1 valor(es); último 27.7061 em 28/12/2026 · SJCF27 · preço de ajuste (boletim oficial da B3) |
| soja_rosario | BCR – Bolsa de Comercio de Rosario | ✅ ok | 1 valor(es); último 585000.0 em 23/12/2026 · tabela 'Precios Cámara Arbitral de Cereales de Rosario* / Cotizacion' · linha 'Soja' · coluna '23/12/2026' |
| milho_cbot | BCR – Bolsa de Comercio de Rosario | ✅ ok | 1 valor(es); último 4.375103 em 28/12/2026 · tabela 'Precios Chicago/Kansas / Cotizaciones Internacionales / Home' · linha 'Mar-27' · coluna 'nº 6, pela posição |
| milho_campinas | Canal Rural | ✅ ok | 1 valor(es); último 67.0 em 28/12/2026 · regex 'Campinas\s+SP\s+[^$]{0,40}?R\$\s*([\d.]+' |
| milho_campinas | CEPEA / ESALQ | ✅ ok | 1 valor(es); último 65.88 em 28/12/2026 · regex '\d{2}/\d{2}/\d{4}\s+([\d.]+,\d{2})' |
| milho_b3 | B3 Agro | ✅ ok | 1 valor(es); último 67.29 em 28/12/2026 · CCMF27 · preço de ajuste (boletim oficial da B3) |
| milho_b3_2 | B3 Agro | ✅ ok | 1 valor(es); último 72.58 em 28/12/2026 · CCMH27 · preço de ajuste (boletim oficial da B3) |
| trigo_cbot | BCR – Bolsa de Comercio de Rosario | ✅ ok | 1 valor(es); último 5.380232 em 28/12/2026 · tabela 'Precios Chicago/Kansas / Cotizaciones Internacionales / Home' · linha 'Mar-27' · coluna 'nº 2, pela posição |
| trigo_parana | Canal Rural | ✅ ok | 1 valor(es); último 1600.0 em 28/12/2026 · regex 'Ponta Grossa\s+PR\s+[^$]{0,40}?R\$\s*([\' |
| trigo_rs | Canal Rural | ✅ ok | 1 valor(es); último 1480.0 em 28/12/2026 · regex 'Porto Alegre\s+RS\s+[^$]{0,40}?R\$\s*([\' |
| algodao_cepea | Canal Rural | ✅ ok | 1 valor(es); último 434.0 em 28/12/2026 · regex 'Rondon[oó]polis\s+MT\s+[^$]{0,40}?R\$\s*' · convertido de R$/lb (×100) |
| caroco_algodao_mt | Agrolink | ✅ ok | 1 valor(es); último 721.0 em 18/12/2026 · tabela '' · linha 'Cuiabá (MT)' · coluna 'Preço (R$)' |
| caroco_algodao_ba | Agrolink | ✅ ok | 1 valor(es); último 953.33 em 28/12/2026 · tabela '' · linha 'Barreiras (BA)' · coluna 'Preço (R$)' |
| cafe_arabica_b3 | B3 Agro | ✅ ok | 1 valor(es); último 359.5 em 28/12/2026 · ICFH27 · preço de ajuste (boletim oficial da B3) |
| cafe_conilon_b3 | B3 Agro | ✅ ok | 1 valor(es); último 838.6 em 28/12/2026 · CNLF27 · preço de ajuste (boletim oficial da B3) |
| cafe_arabica_cepea | Canal Rural | ✅ ok | 1 valor(es); último 1895.0 em 28/12/2026 · regex 'Sul de Minas\s+MG\s+[^$]{0,40}?R\$\s*([\' |
| cafe_manhuacu | Agrolink | ✅ ok | 1 valor(es); último 1755.0 em 28/12/2026 · tabela '' · linha 'Manhuaçu (MG)' · coluna 'Preço (R$)' |
| boi_gordo_cepea | Canal Rural | ✅ ok | 1 valor(es); último 395.0 em 28/12/2026 · regex 'S[aã]o Paulo\s+SP\s+arroba\s+R\$\s*([\d.' |
| boi_gordo_cepea | CEPEA / ESALQ | ✅ ok | 1 valor(es); último 396.0 em 28/12/2026 · regex '\d{2}/\d{2}/\d{4}\s+([\d.]+,\d{2})' |
| boi_b3 | B3 Agro | ✅ ok | 1 valor(es); último 396.0 em 28/12/2026 · BGIZ26 · preço de ajuste (boletim oficial da B3) |

## Notícias

| Fonte | Região | Status | Modo | Na janela | Lidos | Feed / mensagem |
|---|---|---|---|---|---|---|
| Farmnews | Brasil | ❌ falha | — | 0 | 0 | página e feed inacessíveis (www.farmnews.com.br fora do alcance nesta execução (falhas de conexão repetidas)) |
| AgFeed | Brasil | ✅ ok | rss | 8 | 10 | https://agfeed.com.br/feed/ |
| Canal Rural | Brasil | ✅ ok | rss | 10 | 10 | https://www.canalrural.com.br/feed/ |
| Globo Rural | Brasil | ✅ ok | rss | 22 | 30 | https://globorural.globo.com/rss/globorural |
| Agrolink | Brasil | ✅ ok | rss | 25 | 30 | https://www.agrolink.com.br/rss/noticias.rss |
| Money Times Agro | Brasil | ✅ ok | rss | 10 | 10 | https://www.moneytimes.com.br/feed/ |
| Infobae Campo | Argentina | ✅ ok | pagina | 0 | 10 |  |
| Clarín Rural | Argentina | ✅ ok | rss | 10 | 10 | https://www.clarin.com/rss |
| Bichos de Campo | Argentina | ✅ ok | rss | 10 | 10 | https://bichosdecampo.com/feed/ |
| farmdoc daily (Univ. de Illinois) | Internacional | ✅ ok | rss | 1 | 10 | https://farmdocdaily.illinois.edu/feed |
| Brownfield Ag News | Internacional | ✅ ok | rss | 0 | 20 | https://www.brownfieldagnews.com/feed/ |
| Pro Farmer | Internacional | ✅ ok | pagina | 6 | 8 |  |
| World Grain | Internacional | ✅ ok | pagina | 5 | 10 |  |
| eFeedLink | China | ✅ ok | rss | 30 | 30 | https://www.efeedlink.com/rss.xml |

Legenda: ✅ ok · ❌ erro · 🚫 bloqueado pelo robots.txt do site · ⚠️ sem itens · ⏸️ desativada