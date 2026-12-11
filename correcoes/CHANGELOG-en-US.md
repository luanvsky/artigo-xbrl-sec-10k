# CHANGELOG — Artigo XBRL em inglês (en-US) corrigido

**Original:** `Artigo_XBRL_en-US.md` do repositório público
`luanvsky/artigo-xbrl-sec-10k` (branch `master`, 496 linhas, 55.844 bytes,
blob SHA-256 `d72b2a933305a545b66d8e040db4938c966d57af55304f3b7a129b5c1b065264`,
blob GitHub `d535ff038a6521dc826866688ba70bf073b255ef`), baixado em 09/12/2026
via `https://raw.githubusercontent.com/luanvsky/artigo-xbrl-sec-10k/master/Artigo_XBRL_en-US.md`
— **não modificado; nada foi enviado ao GitHub.**

**Corrigido:** `Artigo_XBRL_en-US-corrigido.md` (497 linhas), neste mesmo
diretório.

**Data:** 09/12/2026. **Base:** as mesmas 7 correções aplicadas à versão
pt-BR em `artigo-xbrl-pt-BR-corrigido.md` (ver `CHANGELOG.md` do XBRL
pt-BR), traduzidas para o texto em inglês. Conferido por `diff` contra o
original baixado: nada além das correções listadas abaixo mudou.

**Regras aplicadas:** nenhuma alteração no GitHub (sem push, commit ou PR);
nenhum dado, nome, afiliação, venue, motivo ou número inventado.

---

## 1. Table 3.1 — códigos das classes em H1 e H2

- **Local:** Table 3.1, linhas 105–106 do original (mesmas linhas no corrigido).
- **Mudança:**
  - H1: "Structural/Schema is the most prevalent class." →
    "Structural/Schema (`ESTRUTURA_SCHEMA`) is the most prevalent class."
  - H2: "The sum of Structural/Schema and Type/Format exceeds the sum of the
    remaining classes." → "The sum of Structural/Schema (`ESTRUTURA_SCHEMA`)
    and Type/Format (`TIPO_FORMATO`) exceeds the sum of the remaining classes."
- **Motivo:** fechar a correspondência entre os nomes em prosa usados em H1/H2
  e os códigos da taxonomia de 11 classes usada no resto do artigo (resumo,
  §4.3, Table 4.4). Espelha a edição 1 da versão pt-BR.

## 2. §3.4, passo 3 — taxonomia de 11 classes (substitui os 6 rótulos antigos)

- **Local:** §3.4, passo 3, linha 213 do original (linha 215 no corrigido).
- **Mudança:** o passo 3 listava 6 rótulos — Structural/Schema, Type/Format,
  Semantic/Value, Relational/Referential, Presentation, Other. Substituído
  pelo texto:
  > 3. **Classification by defect class:** each occurrence was classified into
  > one of the eleven classes of the codebook — `ESTRUTURA_SCHEMA`,
  > `DIMENSIONAL`, `TAXONOMIA_CONCEITO`, `IXBRL_EXIBICAO`, `CALCULO`,
  > `REGRA_SEMANTICA`, `CONSISTENCIA`, `TIPO_FORMATO`, `FORMULA`, `EXTENSAO`,
  > and `NAO_CLASSIFICAVEL` — using the Coder Guide
  > (`Guia_Codificador_XBRL_v0.1.md`) and Classification Codebook
  > (`Codebook_Classificacao_XBRL_v0.1.md`). Three classes (`FORMULA`,
  > `EXTENSAO`, `NAO_CLASSIFICAVEL`) had no occurrences in the main sample
  > (Table 4.4).
- **Motivo:** o passo 3 divergia da taxonomia efetivamente usada: o resumo fala
  em "a taxonomy of eleven classes", a §4.3 em "the same guide with eleven
  categories" e a Table 4.4 lista as 11 classes. A Table 4.3 mostra 8 rótulos usados nos 30 tipos de mensagem;
  as 3 restantes tiveram 0 ocorrências. 8 + 3 = 11 — só a descrição da §3.4
  estava errada, não os números. Espelha a edição 2 da versão pt-BR.

## 3. §3.2.4 — parágrafo do piloto Q2 × amostra principal Q1

- **Local:** fim da §3.2.4, inserido após "…the main sample was collected
  following the same validated procedure." (linha 185 do original), linhas
  187–188 no corrigido.
- **Mudança:** inserido o parágrafo:
  > The pilot used an independent set of 10 submissions from the second
  > quarter of 2026 (570 eligible records), not a subsample of the main sample
  > from the first quarter of 2026 (4,262 eligible records). Because it was
  > instrumental — calibrating the protocol and the codebook before the main
  > study, with the same validation configuration and the same seed — the
  > difference in quarters does not affect the main sample estimates, and the
  > pilot results were not aggregated with those of the main study.
- **Motivo:** o texto não explicava por que o piloto usou o 2º trimestre
  enquanto a amostra principal é do 1º trimestre. A explicação já era
  sustentada pelo texto: a §3.2.4 define o piloto como instrumental, a §5.5
  diz que ele "is a measurement and repeatability check, not a test of H1 or
  H2", e a configuração (Arelle 2.45.3, `efm-blocking`, EFM v78, seed
  `20261220`) foi mantida idêntica entre piloto e amostra principal. Espelha
  a edição 3 da versão pt-BR.

## 4. §4.1 — versão curta do piloto

- **Local:** §4.1, inserido após o primeiro parágrafo (linha 240 do original),
  linhas 244–245 no corrigido.
- **Mudança:** inserida a frase curta:
  > The pilot is an independent calibration set from the second quarter of
  > 2026; its results were not aggregated with the main sample from the first
  > quarter.
- **Motivo/fonte:** espelha a edição 4 da versão pt-BR ("Versão curta, para
  a §4.1").

## 5. Referências — URL verificada do manual da SEC (EFM v78)

- **Local:** seção "Software, Standards, and Technical Documentation", linha
  487 do original (linha 491 no corrigido).
- **Mudança:** a referência
  > U.S. SECURITIES AND EXCHANGE COMMISSION. **EDGAR Filer Manual, Volume II:
  > EDGAR filing**, Release 26.3 (EFM v78). Washington, DC: SEC, 2026.
  passou a incluir URL e data de acesso:
  > U.S. SECURITIES AND EXCHANGE COMMISSION. **EDGAR Filer Manual, Volume II:
  > EDGAR filing**, Release 26.3 (EFM v78). Washington, DC: SEC, 2026.
  > Available at: https://www.sec.gov/files/edgar/filermanual/edgarfm-vol2-v78.pdf.
  > Accessed: Dec 9, 2026.
- **Motivo/fonte:** verificação feita em 09/12/2026 — a página-índice da SEC
  (https://www.sec.gov/edgar/filermanual) lista "9/14/2026 — Volume II: EDGAR
  Filing (Version 78) (PDF)" e o PDF tem cabeçalho "September 14, 2026 VERSION
  78", Release 26.3 / EFM v78. **A v79 (07/12/2026) NÃO foi usada**, porque a
  validação do estudo usou a v78. Espelha a edição 5 da versão pt-BR.

## 6. Remoção do bloco "Author note"

- **Local:** fim do arquivo, linhas 494–497 do original (mais o separador
  `---` da linha 495, que só isolava a nota).
- **Mudança:** bloco inteiro removido, do "**Author note:**" até "The funding
  field needs to be completed." O arquivo corrigido termina agora na última
  referência (XBRL US, XULE).
- **Motivo:** a nota era interna e pedia (a) confirmar a URL direta do manual
  da SEC e a data de acesso — resolvido no item 5 acima — e (b) preencher o
  campo de financiamento — ver item 7. Não deve ir para submissão. Espelha a
  edição 6 da versão pt-BR.

## 7. Financiamento — mantido, sem campo a preencher

- **Local:** seção Declarations, linha 438 do original (mesma linha no
  corrigido).
- **Mudança:** nenhuma — mantida a declaração existente:
  > **Funding:** No external funding was received for this study. The authors
  > received no financial support from funding agencies, commercial entities,
  > or non-profit sectors for this research.
- **Motivo:** não há campo de financiamento a preencher; a "Author note"
  (item 6) é que estava desatualizada ao pedir o preenchimento. Espelha a
  edição 7 da versão pt-BR.

---

## O que NÃO foi feito — bloqueado / pendente

1. **Motivo prático do piloto ter usado o 2º trimestre** — BLOQUEADO.
   O texto não registra por que o piloto usou o Q2. Nenhum motivo foi
   inventado. **Quem precisa fornecer:** Prof. Fábio Gomes Rocha (orientador)
   — confirmar se houve um motivo prático (ex.: disponibilidade dos dados
   quando o piloto foi executado). Sem ele, o parágrafo do item 3 já resolve a
   objeção metodológica; com ele, basta acrescentar uma oração. Vale para as
   duas versões (pt-BR e en-US).
2. **Aprovação dos códigos em H1/H2 e do texto do piloto** — PENDENTE DE
   DECISÃO DO ORIENTADOR. Os acréscimos dos itens 1 e 3 seguem o texto pronto
   do documento de correções, mas a decisão final é do Prof. Fábio Gomes
   Rocha antes da submissão (cronograma XBRL: 20/12/2026). Vale para as duas
   versões.
3. **A outra versão em inglês (`Artigo_XBRL_en.md`) NÃO foi corrigida.**
   O repositório tem um segundo arquivo em inglês, `Artigo_XBRL_en.md`
   (312 linhas, 27.765 bytes): é uma versão curta (short paper, 6–8 páginas)
   para o **ESEM 2027 — International Symposium on Empirical Software
   Engineering and Measurement**, com estrutura própria (§3.4 é "Experiment
   Planning", outra numeração) — não é a mesma versão do artigo completo e
   não recebeu nenhuma das 7 correções acima. **Quem precisa decidir:**
   Victor — se o short paper do ESEM 2027 vai ser submetido, ele precisa de
   uma revisão própria antes (verificar se tem nota interna, §3.4 e
   financiamento equivalentes). Não confundir os dois arquivos em inglês.
