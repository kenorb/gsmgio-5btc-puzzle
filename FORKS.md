# FORKS.md — mapa da mescla dos forks

Este repositório começou como o arquivo público de hints do puzzle GSMG.IO 5 BTC
(`puzzlehunt/gsmgio-5btc-puzzle`). Em 2026-12-10 foi feito um levantamento dos forks
públicos e os nove forks com conteúdo útil foram mesclados na branch local
**`master-kenorb`** (o agregador do kenorb, que já estava 48 commits à frente do
upstream). Este documento registra o que cada fork trouxe, onde o material vive agora
e o nível de confiança de cada documento de topo herdado das mesclas.

**A fonte de verdade do estado do puzzle continua sendo `ENDGAME.md`.** Nenhum
documento listado aqui substitui o oráculo duro de lá.

## Remotes

`origin` aponta para o repositório canônico `puzzlehunt/gsmgio-5btc-puzzle`. Os forks
levantados ficam registrados como remotes para preservar a proveniência:

| Remote | Destino na mescla | O que trouxe |
|---|---|---|
| `loginwashere` | mesclado | ledger de negativos numerados por fase (nov/2026), `scripts/` |
| `BESCLLC` | mesclado | alegação yellow/blue-primes `(-41,-17)` (**não verificada**); os arquivos de `solver/` que colidiam com os locais ficaram em `solver/bescllc/` |
| `devjotaduo` | mesclado | 145 commits, incl. a observação de que 23/16/7 vêm do roteiro de *Matrix Reloaded* |
| `halbgott29a` | mesclado | `findings-update-2026-11` — achados de sessão, validação do oráculo, negativos |
| `Naddiseo` | mesclado | hints de 2026-07-12, `unverified/11110.md`, `ANALYSIS.md`, `MISSING_INFO.md`, `reports/` |
| `hossein2002426` | mesclado | probes do Salphaseion (`results/`, `research/`, `scripts/`); a reescrita do README dele foi preservada como `salphaseion-decode-notes-hossein.md` |
| `sebasa` | mesclado | informações de decodificação do Salphaseion, `spectogram.png`, `follow_the_white_rabbit.png`, kit `bruteforce/` |
| `consigcody94` | mesclado | documento de pesquisa da cadeia verificada; `GAP_ANALYSIS.md` veio de uma branch `claude/` dele |
| `rutherlesprojetos-bit` | mesclado | testes de senha; a leva de documentos em português de nov/2025 (`INDEX.md`, `RESUMO_FINAL.md`, `SOLUCAO_PENDENTE.md`, `RECOMENDACOES.md`, `ANALISE_E_PROXIMOS_PASSOS.md`) |
| `nathansenn`, `loureed691`, `hethsnow`, `Bradferd247`, `giorgos3215` | contidos | o conteúdo deles já entrava pelos merges acima (`CRACKING_ATTEMPTS.md` veio de uma branch `claude/` do nathansenn; `SOLUTION.md`/`QUICKREF.md` de uma branch `copilot/` do loureed691); nenhum merge separado era necessário |
| `tanonen`, `Sazapz`, `Botchendal777`, `deramatamara-lab` | não mesclados | sem conteúdo novo relevante (junk forks) |

## Decisões de resolução

- **Descartado na resolução:** a alegação do README de que o XOR dos sete tokens
  (`matrixsumlist`, `enter`, `lastwordsbeforearchichoice`, `thispassword`,
  `yourlastcommand`, `secondanswer`) "decifrava" o Cosmic Duality com a chave derivada
  `a795de11…`. É acidente de padding: `CRACKING_ATTEMPTS.md` registra o mesmo teste
  como *garbage* e `ENDGAME.md` §4.C classifica `a795de11`/`818af53d` como ruído.
  A alegação sobrevive apenas como registro refutado em `GAP_ANALYSIS.md` (que a
  apresenta como "SOLVED" — ver o aviso no topo desse arquivo).
- **Restaurado:** as exclusões de imagens de hint que dois forks fizeram (`hints/`
  permanece completo).
- **Preservado com atribuição:** a reescrita do README do hossein2002426 virou
  `salphaseion-decode-notes-hossein.md` em vez de substituir o README agregador.
- **Sem colisão:** onde os arquivos de um fork colidiam com os locais (`solver/` do
  BESCLLC), o material do fork ficou em um subdiretório próprio (`solver/bescllc/`).

## Nível de confiança dos documentos de topo

| Documento | Origem | Estado |
|---|---|---|
| `README.md` | kenorb (agregador; arquivo de hints do upstream) | atual — fases 0–3.2 |
| `ENDGAME.md` | kenorb | **fonte de verdade** do endgame |
| `FINDINGS.md` | kenorb (sessões 1–3, nov/2026) | negativos reproduzidos, atual |
| `AGENTS.md`, `CLAUDE.md` | kenorb | guia de trabalho, atual |
| `ANALYSIS.md`, `MISSING_INFO.md` | Naddiseo (dez/2025) | retrato datado; saldo/estado da época |
| `CRACKING_ATTEMPTS.md` | nathansenn via agente (nov/2025) | registro de negativos — válido como histórico |
| `GAP_ANALYSIS.md` | consigc94 via agente (dez/2025) | **contém alegação refutada** ("7 passwords SOLVED"); ver aviso no topo |
| `SOLUTION.md`, `QUICKREF.md` | loureed691 via copilot (jan/2026) | cobre só as fases 0–3.2; o título "Complete Solution Guide" exagera — ver aviso no topo |
| `INDEX.md`, `RESUMO_FINAL.md`, `SOLUCAO_PENDENTE.md`, `RECOMENDACOES.md`, `ANALISE_E_PROXIMOS_PASSOS.md` | rutherles (autor original), nov/2025 | histórico do início da pesquisa; o `INDEX.md` aponta para a ordem de leitura antiga |

## Diretórios trazidos ou expandido pelos forks

| Diretório | Origem | Conteúdo |
|---|---|---|
| `results/`, `research/`, `scripts/` (parte) | hossein2002426 | probes do Salphaseion: TSV de resultados, cadeia de leitura verificada (o próprio documento nega ser chave privada), scripts de reprodução |
| `bruteforce/` | rutherles/sebasa | kit de teste de senhas (`web_brute.py`, wordlist, segredos de fase) |
| `reports/` | Naddiseo | `puzzle_simulation.html` gerado por `scripts/puzzle_simulation.py` |
| `raw/` | hossein2002426 | `Salphaseion_decode_raw.txt` (fonte das notas de decodificação) |
| `unverified/` | upstream + Naddiseo | soluções não verificadas, no padrão do upstream |
| `wordlists/` | kenorb | listas de palavras (`bip39/`, `gsmg/`, `matrix/`) |
| `doc/` | kenorb | ~200 páginas de auditoria do endgame (`GSMG_*.md`, MOCs, `Brainstorms/`); índice por fase em `doc/GSMG_PHASE_INDEX.md` |
| `solver/bescllc/` | BESCLLC | os arquivos de `solver/` do fork, preservados sem colidir |
