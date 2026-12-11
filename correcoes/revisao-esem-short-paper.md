# Revisão — XBRL short paper ESEM 2027 (`Artigo_XBRL_en.md`)

**Data:** 09/12/2026, ~22:36 UTC.
**Original:** `Artigo_XBRL_en.md`, repositório público
`luanvsky/artigo-xbrl-sec-10k` (branch `master`), lido em
`https://raw.githubusercontent.com/luanvsky/artigo-xbrl-sec-10k/master/Artigo_XBRL_en.md`
— **não modificado; nada foi enviado ao GitHub.**
**Comparado com:** `Artigo_XBRL_en-US-corrigido.md` (artigo completo em
inglês, 497 linhas, com as 7 correções aplicadas) e seu `CHANGELOG-en-US.md`,
em `~/workspace/dissertacao/correcoes/xbrl/`.

**Atenção — contagem de linhas:** o `CHANGELOG-en-US.md` registra este
arquivo com 312 linhas / 27.765 bytes, mas a leitura feita nesta revisão
mostrou 590 linhas. Pode ter havido atualização do arquivo no repositório
depois do changelog, ou contagem diferente. As edições abaixo estão
ancoradas por seção e por texto citado, não só por número de linha — conferir
contra um download novo antes de aplicar.

## O que é este arquivo

Short paper (6–8 páginas), trilha Empirical Software Engineering, para o
**ESEM 2027 — International Symposium on Empirical Software Engineering
and Measurement**. Mesmo estudo do artigo completo (100 10-K do 1º trimestre
de 2026, Arelle 2.45.3, EFM v78, 10.764 ocorrências), mas com estrutura
própria: §3.4 aqui é "Experiment Planning", não a taxonomia.

**Prazo:** não consta no arquivo e não foi verificado nesta revisão — a busca
web feita hoje não retornou datas confiáveis do ESEM 2027 (o primeiro
resultado era de outra conferência). **Não confundir com o cronograma de
20/12/2026, que é do artigo completo.** Verificar o CFP oficial do ESEM 2027
antes de afirmar qualquer data.

---

## 1. Correções prontas para aplicar (seguras, espelham o artigo completo)

### 1a. Referência do manual da SEC — acrescentar URL e data de acesso

- **Local:** seção "Software, standards, and technical documentation", a
  referência:
  > U.S. Securities and Exchange Commission. (2026). *EDGAR Filer Manual,
  > Volume II: EDGAR filing*, Release 26.3 (EFM v78). Washington, DC: SEC.
- **Mudança:** passar a incluir URL e data de acesso, como no artigo completo:
  > U.S. Securities and Exchange Commission. (2026). *EDGAR Filer Manual,
  > Volume II: EDGAR filing*, Release 26.3 (EFM v78). Washington, DC: SEC.
  > Available at: https://www.sec.gov/files/edgar/filermanual/edgarfm-vol2-v78.pdf.
  > Accessed: Dec 9, 2026.
- **Motivo:** mesma verificação de 09/12/2026 do artigo completo — a
  página-índice da SEC lista "9/14/2026 — Volume II: EDGAR Filing
  (Version 78)" e o PDF tem cabeçalho "September 14, 2026 VERSION 78",
  Release 26.3 / EFM v78. **A v79 (07/12/2026) NÃO deve substituir a
  citação**, porque a validação usou a v78.

### 1b. Remover o bloco "Author note" no fim do arquivo

- **Local:** fim do arquivo, após a última referência (XBRL US, XULE).
- **Mudança:** remover o bloco inteiro, do "**Author note:**" até "confirm
  the direct URL of the manual and the access date." O texto completo é:
  > **Author note:** Academic references were transcribed from the reference
  > list of the base article (Skrypnyk & Ivanovych, 2026) and verified against
  > the PDF `INTEGRATION OF XBRL TECHNOLOGY IN PUBLIC SECTOR.pdf`. Technical
  > sources were verified on 27/11/2026: the XBRL US and SEC repositories and
  > pages returned HTTP 200. The EDGAR Filer Manual PDF could not be verified
  > due to automated blocking on the SEC website; the cited version (Release
  > 26.3, EFM v78) comes from the execution manifest, which records commit
  > `4891c4c` of the Arelle-EDGAR plugin corresponding to `edgar26.3`. Before
  > submission, confirm the direct URL of the manual and the access date.
- **Motivo:** nota interna; o item que ela pedia (URL + data de acesso) está
  resolvido no item 1a acima. Não deve ir para submissão.

### 1c. Financiamento — já está certo, nenhuma mudança

- **Local:** seção Declarations.
- **Verificado:** "**Funding:** No external funding was received for this
  study. ..." — igual ao artigo completo. A nota interna deste arquivo não
  pede preenchimento de financiamento (só a URL do manual), então não há
  conflito aqui.

---

## 2. O que NÃO se aplica deste arquivo (não copiar as 7 correções às cegas)

- **Códigos em H1/H2 — não aplicável.** As hipóteses do short paper são
  outras: H1 "defects concentrate in a small number of rule classes", H2
  "occurrence counts and filing-level prevalence rank almost inversely", H3
  "repeatability", H4 "kappa above 0.80" (§3.2). Não há H1/H2 no sentido do
  artigo completo para receber os códigos `ESTRUTURA_SCHEMA` /
  `TIPO_FORMATO`.
- **§3.4 com as 11 classes — não aplicável.** A §3.4 do short paper é
  "Experiment Planning" (tipo de estudo, grupo, controle, amostragem,
  instrumento, medição). Não há lista de 6 rótulos para substituir.
- **Parágrafo do piloto Q2 — não aplicável como está.** O short paper nunca
  diz em que trimestre foi o piloto ("second quarter" não aparece no texto).
  O piloto só é mencionado como 10 formulários (§6.1), pelas planilhas de
  codificação devolvidas em 27/11/2026 (§3.6 e §6.4) e pelo manifesto
  `piloto_SEC/manifest.json` (§7). Não há contradição Q1 × Q2 para explicar
  aqui — a menos que se queira acrescentar a informação, o que é decisão do
  orientador.

---

## 3. Inconsistências reais com o artigo completo — decidir com o Prof. Fábio antes de submeter

Nada abaixo foi alterado. São divergências entre as duas versões em inglês
do mesmo estudo; corrigir uma delas às cegas criaria um erro novo.

### 3a. Tabela 1 do short paper × Tabela 4.4 do artigo completo

O resumo do short paper diz "classified 30 message types into an 11-class
taxonomy", e a §3.6 repete "11-class taxonomy" — mas a Tabela 1 (§4.2) usa
**8 rótulos diferentes**, com contagens que não batem com a Tabela 4.4 do
artigo completo. O total fecha nos dois (10.764), o que torna a divergência
fácil de passar despercebida:

| Rótulo (short, Tabela 1) | Ocorrências | Arquivos | Classe correspondente (completo, Tabela 4.4) | Ocorrências | Arquivos |
|---|---|---|---|---|---|
| STRUCTURAL | 3.380 | 74 | `ESTRUTURA_SCHEMA` | 3.380 | 9 |
| INLINE_XBRL | 2.847 | 86 | `IXBRL_EXIBICAO` | 1.477 | 83 |
| DEPRECATED_CONCEPT | 1.523 | 74 | `TAXONOMIA_CONCEITO` | 2.648 | 75 |
| HIDDEN_FACT | 1.102 | 83 | — (não há classe com esse total) | — | — |
| REFERENCE | 891 | 61 | — | — | — |
| CALCULATION | 445 | 38 | `CALCULO` | 11 | 3 |
| PRESENTATION | 289 | 29 | — | — | — |
| LABEL | 287 | 31 | — | — | — |

Soma da Tabela 1 conferida: 3.380 + 2.847 + 1.523 + 1.102 + 891 + 445 + 289
+ 287 = 10.764 ✓. Ou seja, a tabela é internamente consistente, mas usa
outra classificação (parece agrupamento por código de mensagem, não a
taxonomia de 11 classes). Exemplos do desencontro: STRUCTURAL tem as mesmas
3.380 ocorrências, mas 74 arquivos no short contra 9 no completo;
CALCULATION tem 445 ocorrências contra 11 de `CALCULO` no completo.

A resposta da RQ2 no próprio short paper (§4.2) também mistura os níveis:
diz que fatos ocultos afetam 83 arquivos e conceitos depreciados 74 — esses
são números de **código** (EFM.6.05.42 em 74 arquivos; hidden-fact em 83),
não de classe da Tabela 1.

**Decisão pendente:** alinhar a Tabela 1 com a Tabela 4.4 do artigo completo
(11 classes, mesmos números) ou manter a classificação própria do short
paper e explicitar que ela é diferente — e, nesse caso, corrigir o resumo e
a §3.6, que afirmam a taxonomia de 11 classes.

### 3b. Hipóteses redefinidas

| | Artigo completo | Short paper (§3.2) |
|---|---|---|
| H1 | Structural/Schema é a classe mais prevalente | Defeitos se concentram em poucas classes de regras |
| H2 | Structural/Schema + Tipo/Formato superam as demais | Contagem de ocorrências e prevalência por arquivo ordenam as classes quase inversamente |
| H3 | kappa ≥ 0,61 entre codificadores | O processo de validação é repetível |
| H4 | Determinismo do validador | kappa acima de 0,80 |

O kappa obtido (0,918) passa nos dois limiares (0,61 e 0,80), então nenhum
resultado muda — mas o protocolo declarado diverge entre as duas versões do
mesmo estudo, e um revisor que leia as duas pode apontar. Decidir se o short
paper mantém hipóteses próprias (e então o texto deve dizer isso) ou se
alinha com o artigo completo.

### 3c. Submissão dupla — pergunta para o orientador

O short paper e o artigo completo relatam o mesmo estudo para veículos
diferentes. Confirmar com o Prof. Fábio: o short paper é uma submissão
independente ao ESEM 2027 (verificar a política de submissão dupla do evento
e se o artigo completo já foi submetido a outro veículo), ou uma versão
condensada de divulgação? A resposta muda o que precisa ser alinhado.

---

## Resumo do que falta

- [ ] Aplicar 1a (URL da SEC) e 1b (remover Author note) — texto pronto acima.
- [ ] Decidir 3a: Tabela 1 alinhada à Tabela 4.4 do completo, ou classificação
      própria explicitada (com correção do resumo/§3.6).
- [ ] Decidir 3b: hipóteses próprias do short paper ou alinhadas ao completo.
- [ ] Confirmar 3c: submissão independente ao ESEM 2027 e política de
      submissão dupla; confirmar prazo e regras no CFP oficial do ESEM 2027.
- [ ] Verificar a contagem de linhas do arquivo (312 no changelog × 590 na
      leitura desta revisão) contra um download novo antes de aplicar edições
      por número de linha.
