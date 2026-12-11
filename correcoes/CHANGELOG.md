# CHANGELOG — Artigo XBRL (pt-BR) corrigido

**Original:** `~/workspace/artigos/artigo-xbrl-pt-BR.md` (1.057 linhas, SHA-256
`bd27cf4dde290661f75fde25f135a9d03891fb838793a3f0b77320e52eba6d6b`) — **não
modificado**.

**Corrigido:** `artigo-xbrl-pt-BR-corrigido.md` (1.061 linhas), neste mesmo
diretório.

**Data:** 09/12/2026. **Base:** `~/workspace/dissertacao/correcoes-xbrl-3.4-sec-manual.md`
(correções preparadas e verificadas em 09/12/2026) e
`~/workspace/dissertacao/checklist-submissao-e-mensagem-orientador.md`.

**Regras aplicadas:** nenhuma alteração no GitHub (sem push, commit ou PR);
nenhum dado, nome, afiliação, venue, motivo ou número inventado; nada além
das correções listadas abaixo foi alterado — conferido por `diff` contra o
original.

---

## 1. Quadro 3.1 — códigos das classes em H1 e H2

- **Local:** Quadro 3.1, linhas 228–229 do original (mesmas linhas no corrigido).
- **Mudança:**
  - H1: "Estrutural/Esquema é a classe mais prevalente." →
    "Estrutural/Esquema (`ESTRUTURA_SCHEMA`) é a classe mais prevalente."
  - H2: "A soma de Estrutural/Esquema e Tipo/Formato supera a soma das demais
    classes." → "A soma de Estrutural/Esquema (`ESTRUTURA_SCHEMA`) e
    Tipo/Formato (`TIPO_FORMATO`) supera a soma das demais classes."
- **Motivo:** fechar a correspondência entre os nomes em prosa usados em H1/H2
  e os códigos da taxonomia de 11 classes usada no resto do artigo (resumo,
  §4.3, Quadro 4.4).
- **Fonte:** `correcoes-xbrl-3.4-sec-manual.md`, item 2 ("Coerência com o resto
  do texto"). Nenhum mapeamento 1:1 entre os 6 rótulos antigos e as 11 classes
  foi inventado — os rótulos antigos não correspondem à taxonomia usada.

## 2. §3.4, passo 3 — taxonomia de 11 classes (substitui os 6 rótulos antigos)

- **Local:** §3.4, passo 3, linhas 461–464 do original (linhas 468–475 no
  corrigido).
- **Mudança:** o passo 3 listava 6 rótulos — Estrutural/Esquema, Tipo/Formato,
  Semântica/Valor, Relacional/Referencial, Apresentação, Outro. Substituído
  pelo texto pronto:
  > 3. **Classificação por classe de defeito:** cada ocorrência foi classificada
  > em uma das onze classes do codebook — `ESTRUTURA_SCHEMA`, `DIMENSIONAL`,
  > `TAXONOMIA_CONCEITO`, `IXBRL_EXIBICAO`, `CALCULO`, `REGRA_SEMANTICA`,
  > `CONSISTENCIA`, `TIPO_FORMATO`, `FORMULA`, `EXTENSAO` e `NAO_CLASSIFICAVEL`
  > — usando o Guia do Codificador (`Guia_Codificador_XBRL_v0.1.md`) e o
  > Codebook de Classificação (`Codebook_Classificacao_XBRL_v0.1.md`). Três
  > classes (`FORMULA`, `EXTENSAO`, `NAO_CLASSIFICAVEL`) não tiveram
  > ocorrências na amostra principal (Quadro 4.4).
- **Motivo:** o passo 3 divergia da taxonomia efetivamente usada: o resumo fala
  em "taxonomia de onze classes", a §4.3 em "o mesmo guia, com as onze
  categorias" e o Quadro 4.4 lista as 11 classes. O Quadro 4.3 mostra 8 rótulos
  usados nos 30 tipos de mensagem; as 3 restantes tiveram 0 ocorrências. 8 + 3
  = 11 — só a descrição da §3.4 estava errada, não os números.
- **Fonte:** `correcoes-xbrl-3.4-sec-manual.md`, item 2.

## 3. §3.2.4 — parágrafo do piloto Q2 × amostra principal Q1

- **Local:** fim da §3.2.4, inserido após a linha 396 do original ("…a amostra
  principal foi coletada seguindo o mesmo procedimento validado."), linhas
  399–406 no corrigido.
- **Mudança:** inserido o parágrafo pronto:
  > O piloto utilizou um conjunto independente de 10 submissões do segundo
  > trimestre de 2026 (570 registros elegíveis), e não uma subamostra da amostra
  > principal do primeiro trimestre de 2026 (4.262 elegíveis). Por ser
  > instrumental — calibrar o protocolo e o codebook antes do estudo principal,
  > com a mesma configuração de validação e a mesma seed —, a diferença de
  > trimestre não afeta as estimativas da amostra principal, e os resultados do
  > piloto não foram agregados aos do estudo principal.
- **Motivo:** o texto não explicava por que o piloto usou o 2º trimestre
  enquanto a amostra principal é do 1º trimestre. A explicação já era
  sustentada pelo texto: a §3.2.4 define o piloto como instrumental, a §5.5 diz
  que ele "é uma verificação de medição e repetibilidade, não um teste de H1 ou
  H2", e a configuração (Arelle 2.45.3, `efm-blocking`, EFM v78, seed
  `20261220`) foi mantida idêntica entre piloto e amostra principal.
- **Fonte:** `correcoes-xbrl-3.4-sec-manual.md`, item 3.

## 4. §4.1 — versão curta do piloto

- **Local:** §4.1, inserido após o primeiro parágrafo (linhas 527–529 do
  original), linhas 543–545 no corrigido.
- **Mudança:** inserida a frase curta:
  > O piloto é um conjunto independente de calibração do segundo trimestre de
  > 2026; seus resultados não foram agregados à amostra principal do primeiro
  > trimestre.
- **Motivo/fonte:** `correcoes-xbrl-3.4-sec-manual.md`, item 3 ("Versão curta,
  para a §4.1").

## 5. Referências — URL verificada do manual da SEC (EFM v78)

- **Local:** seção "Software, normas e documentação técnica", linhas 1034–1035
  do original (linhas 1049–1051 no corrigido).
- **Mudança:** a referência
  > U.S. SECURITIES AND EXCHANGE COMMISSION. **EDGAR Filer Manual, Volume II:
  > EDGAR filing**, Release 26.3 (EFM v78). Washington, DC: SEC, 2026.
  passou a incluir URL e data de acesso:
  > U.S. SECURITIES AND EXCHANGE COMMISSION. **EDGAR Filer Manual, Volume II:
  > EDGAR filing**, Release 26.3 (EFM v78). Washington, DC: SEC, 2026.
  > Disponível em: https://www.sec.gov/files/edgar/filermanual/edgarfm-vol2-v78.pdf.
  > Acesso em: 9 dez. 2026.
- **Motivo/fonte:** verificação feita em 09/12/2026 — a página-índice da SEC
  (https://www.sec.gov/edgar/filermanual) lista "9/14/2026 — Volume II: EDGAR
  Filing (Version 78) (PDF)" e o PDF tem cabeçalho "September 14, 2026 VERSION
  78", Release 26.3 / EFM v78, confirmando a versão citada e o commit `4891c4c`
  (`edgar26.3`) do plugin Arelle-EDGAR. **A v79 (07/12/2026) NÃO foi usada**,
  porque a validação do estudo usou a v78. Fonte:
  `correcoes-xbrl-3.4-sec-manual.md`, item 1.

## 6. Remoção do bloco "Nota ao autor"

- **Local:** fim do arquivo, linhas 1049–1057 do original (mais o separador
  `---` da linha 1047, que só isolava a nota).
- **Mudança:** bloco inteiro removido, do "**Nota ao autor:**" até "O campo de
  financiamento precisa ser preenchido." O arquivo corrigido termina agora na
  última referência (XBRL US, XULE).
- **Motivo:** a nota era interna e pedia (a) confirmar a URL direta do manual
  da SEC e a data de acesso — resolvido no item 5 acima — e (b) preencher o
  campo de financiamento — ver item 7. Não deve ir para submissão.
- **Fonte:** `correcoes-xbrl-3.4-sec-manual.md`, item 4.

## 7. Financiamento — mantido, sem campo a preencher

- **Local:** seção Declarações, linha 940 do original (linha 957 no corrigido).
- **Mudança:** nenhuma — mantida a declaração existente:
  > **Financiamento:** Não houve financiamento externo para este estudo. Os
  > autores não receberam apoio financeiro de agências de fomento, entidades
  > comerciais ou setores sem fins lucrativos para a realização desta pesquisa.
- **Motivo:** não há campo de financiamento a preencher; a "Nota ao autor"
  (item 6) é que estava desatualizada ao pedir o preenchimento.
- **Fonte:** `correcoes-xbrl-3.4-sec-manual.md`, item 4.

---

## O que NÃO foi feito — bloqueado / pendente

1. **Motivo prático do piloto ter usado o 2º trimestre** — BLOQUEADO.
   O texto não registra por que o piloto usou o Q2. Nenhum motivo foi
   inventado. **Quem precisa fornecer:** Prof. Fábio Gomes Rocha (orientador)
   — confirmar se houve um motivo prático (ex.: disponibilidade dos dados
   quando o piloto foi executado). Sem ele, o parágrafo do item 3 já resolve a
   objeção metodológica; com ele, basta acrescentar uma oração.
2. **Aplicar as mesmas correções à versão em inglês** — PENDENTE.
   A cópia local disponível é só a pt-BR; a versão em inglês não está em
   `~/workspace/artigos/`. **Quem precisa fornecer:** Victor — localizar a
   versão em inglês do artigo para aplicar as correções correspondentes
   (§3.4, H1/H2, piloto Q2, referência da SEC, remoção da nota interna, se
   existir lá).
3. **Aprovação dos códigos em H1/H2 e do texto do piloto** — PENDENTE DE
   DECISÃO DO ORIENTADOR. Os acréscimos dos itens 1 e 3 seguem o texto pronto
   do documento de correções, mas a decisão final é do Prof. Fábio Gomes
   Rocha antes da submissão (cronograma XBRL: 20/12/2026).
4. **Pendências do artigo de Cloud Autoscaling** (Tabelas III–V preliminares,
   afiliações, nome completo de Alisson, referências) — fora do escopo deste
   arquivo; continuam bloqueadas em Alisson (Tabelas III e IV) e Erik
   (Tabela V). Ver `checklist-submissao-e-mensagem-orientador.md`.
