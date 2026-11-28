# Checagem de fontes — 28/11/2026 11:09

## Cotações

| Indicador | Fonte | Status | Detalhe |
|---|---|---|---|
| dolar_ptax | Banco Central do Brasil | ✅ ok | 41 valor(es); último 5.543 em 27/11/2026 · PTAX venda — boletim de fechamento 27/11/2026 13:21 (API olinda.bcb.gov.br) |
| dolar_ptax | AwesomeAPI (checagem cruzada) | ❌ erro | HTTP 429 em https://economia.awesomeapi.com.br/json/last/USD-BRL |
| dolar_ptax | Yahoo Finance (checagem) | ⏸️ inativa | fonte desativada na configuração |
| dolar_futuro_b3 | B3 Agro | ✅ ok | 1 valor(es); último 5527.767 em 27/11/2026 · DOLZ26 · preço de ajuste (boletim oficial da B3) |
| selic_meta | Banco Central do Brasil | ✅ ok | 61 valor(es); último 13.75 em 28/11/2026 · SGS série 432 (API api.bcb.gov.br) |
| petroleo_wti | FRED (Fed de St. Louis) | ✅ ok | 59 valor(es); último 82.24 em 24/11/2026 · CSV DCOILWTICO |
| petroleo_wti | EIA (governo dos EUA) | ⏸️ inativa | opcional — defina o secret EIA_API_KEY no GitHub para ativar |
| petroleo_brent | FRED (Fed de St. Louis) | ✅ ok | 60 valor(es); último 91.8 em 24/11/2026 · CSV DCOILBRENTEU |
| petroleo_brent | EIA (governo dos EUA) | ⏸️ inativa | opcional — defina o secret EIA_API_KEY no GitHub para ativar |
| soja_cbot | BCR – Bolsa de Comercio de Rosario | ✅ ok | 1 valor(es); último 12.662828 em 27/11/2026 · tabela 'Precios Chicago/Kansas / Cotizaciones Internacionales / Home' · linha 'Ene-27' · coluna 'nº 8, pela posiçã |
| farelo_cbot | BCR – Bolsa de Comercio de Rosario | ✅ ok | 1 valor(es); último 366.293982 em 27/11/2026 · tabela 'Precios Chicago/Kansas / Cotizaciones Internacionales / Home' · linha 'Dic-26' · coluna 'nº 12, pela posi |
| oleo_soja_cbot | BCR – Bolsa de Comercio de Rosario | ✅ ok | 1 valor(es); último 58.859005 em 27/11/2026 · tabela 'Precios Chicago/Kansas / Cotizaciones Internacionales / Home' · linha 'Dic-26' · coluna 'nº 10, pela posiç |
| soja_paranagua | Canal Rural | ✅ ok | 1 valor(es); último 170.0 em 27/11/2026 · regex 'Paranagu[aá]\s+PR\s+[^$]{0,40}?R\$\s*([\' |
| soja_parana | Canal Rural | ✅ ok | 1 valor(es); último 159.0 em 27/11/2026 · regex 'Cascavel\s+PR\s+[^$]{0,40}?R\$\s*([\d.]+' |
| soja_uberlandia | Agrolink | ✅ ok | 1 valor(es); último 159.0 em 27/11/2026 · tabela '' · linha 'Soja em Grão Sc 60Kg' · coluna 'Preço (R$)' |
| soja_b3 | B3 Agro | ✅ ok | 1 valor(es); último 27.9156 em 27/11/2026 · SJCF27 · preço de ajuste (boletim oficial da B3) |
| soja_rosario | BCR – Bolsa de Comercio de Rosario | ✅ ok | 1 valor(es); último 570000.0 em 26/11/2026 · tabela 'Precios Cámara Arbitral de Cereales de Rosario* / Cotizacion' · linha 'Soja' · coluna '26/11/2026' |
| milho_cbot | BCR – Bolsa de Comercio de Rosario | ✅ ok | 1 valor(es); último 4.467563 em 27/11/2026 · tabela 'Precios Chicago/Kansas / Cotizaciones Internacionales / Home' · linha 'Dic-26' · coluna 'nº 6, pela posição |
| milho_campinas | Canal Rural | ✅ ok | 1 valor(es); último 68.5 em 27/11/2026 · regex 'Campinas\s+SP\s+[^$]{0,40}?R\$\s*([\d.]+' |
| milho_b3 | B3 Agro | ✅ ok | 1 valor(es); último 70.04 em 27/11/2026 · CCMF27 · preço de ajuste (boletim oficial da B3) |
| milho_b3_2 | B3 Agro | ✅ ok | 1 valor(es); último 75.02 em 27/11/2026 · CCMH27 · preço de ajuste (boletim oficial da B3) |
| trigo_cbot | BCR – Bolsa de Comercio de Rosario | ✅ ok | 1 valor(es); último 5.665178 em 27/11/2026 · tabela 'Precios Chicago/Kansas / Cotizaciones Internacionales / Home' · linha 'Dic-26' · coluna 'nº 2, pela posição |
| trigo_parana | Canal Rural | ❌ erro | falha de conexão em https://www.canalrural.com.br/cotacoes/trigo/: ConnectionError: HTTPSConnectionPool(host='www.canalrural.com.br', port=443): Max retries exc |
| trigo_rs | Canal Rural | ❌ erro | falha de conexão em https://www.canalrural.com.br/cotacoes/trigo/: ConnectionError: HTTPSConnectionPool(host='www.canalrural.com.br', port=443): Max retries exc |
| algodao_cepea | Canal Rural | ❌ erro | www.canalrural.com.br fora do alcance nesta execução (falhas de conexão repetidas) |
| caroco_algodao_mt | Agrolink | ✅ ok | 1 valor(es); último 714.87 em 27/11/2026 · tabela '' · linha 'Cuiabá (MT)' · coluna 'Preço (R$)' |
| caroco_algodao_ba | Agrolink | ✅ ok | 1 valor(es); último 940.0 em 27/11/2026 · tabela '' · linha 'Barreiras (BA)' · coluna 'Preço (R$)' |
| cafe_arabica_b3 | B3 Agro | ✅ ok | 1 valor(es); último 334.2 em 27/11/2026 · ICFZ26 · preço de ajuste (boletim oficial da B3) |
| cafe_conilon_b3 | B3 Agro | ✅ ok | 1 valor(es); último 874.58 em 27/11/2026 · CNLF27 · preço de ajuste (boletim oficial da B3) |
| cafe_arabica_cepea | Canal Rural | ❌ erro | www.canalrural.com.br fora do alcance nesta execução (falhas de conexão repetidas) |
| cafe_manhuacu | Agrolink | ✅ ok | 1 valor(es); último 1659.0 em 27/11/2026 · tabela '' · linha 'Manhuaçu (MG)' · coluna 'Preço (R$)' |
| boi_gordo_cepea | Canal Rural | ❌ erro | www.canalrural.com.br fora do alcance nesta execução (falhas de conexão repetidas) |
| boi_b3 | B3 Agro | ✅ ok | 1 valor(es); último 396.8 em 27/11/2026 · BGIX26 · preço de ajuste (boletim oficial da B3) |

## Notícias

| Fonte | Região | Status | Modo | Na janela | Lidos | Feed / mensagem |
|---|---|---|---|---|---|---|
| Farmnews | Brasil | ✅ ok | rss | 7 | 7 | https://www.farmnews.com.br/feed/ |
| AgFeed | Brasil | ✅ ok | rss | 10 | 10 | https://agfeed.com.br/feed/ |
| Canal Rural | Brasil | ❌ falha | — | 0 | 0 | página e feed inacessíveis (www.canalrural.com.br fora do alcance nesta execução (falhas de conexão repetidas)) |
| Globo Rural | Brasil | ✅ ok | rss | 30 | 30 | https://globorural.globo.com/rss/globorural |
| Agrolink | Brasil | ✅ ok | rss | 30 | 30 | https://www.agrolink.com.br/rss/noticias.rss |
| Money Times Agro | Brasil | ✅ ok | rss | 10 | 10 | https://www.moneytimes.com.br/feed/ |
| Infobae Campo | Argentina | ✅ ok | pagina | 0 | 10 |  |
| Clarín Rural | Argentina | ✅ ok | rss | 10 | 10 | https://www.clarin.com/rss |
| Bichos de Campo | Argentina | ✅ ok | rss | 10 | 10 | https://bichosdecampo.com/feed/ |
| farmdoc daily (Univ. de Illinois) | Internacional | ✅ ok | rss | 1 | 10 | https://farmdocdaily.illinois.edu/feed |
| Brownfield Ag News | Internacional | ✅ ok | rss | 0 | 20 | https://www.brownfieldagnews.com/feed/ |
| Pro Farmer | Internacional | ✅ ok | pagina | 7 | 8 |  |
| World Grain | Internacional | ✅ ok | pagina | 5 | 10 |  |
| eFeedLink | China | ✅ ok | rss | 30 | 30 | https://www.efeedlink.com/rss.xml |

Legenda: ✅ ok · ❌ erro · 🚫 bloqueado pelo robots.txt do site · ⚠️ sem itens · ⏸️ desativada