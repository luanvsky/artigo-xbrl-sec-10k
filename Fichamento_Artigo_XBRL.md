# Fichamento — Empirical Characterization of XBRL Validation Defects in SEC 10-K Filings

**Arquivo do manuscrito:** `Esqueleto_Artigo_XBRL.md`  
**Versão fichada:** 27/11/2026 (após coleta, codificação independente e análise)  
**Autores:** Victor Cesar Santos de Melo; Prof. Dr. Fabio Gomes Rocha; Prof. Dr. Methanias Colaco Junior  
**Status:** conteúdo científico fechado; faltam revisão de literatura, introdução, formatação e submissão

---

## 1. Referência de trabalho

MELO, V. C. S.; ROCHA, F. G.; COLACO JUNIOR, M. **Empirical Characterization of
XBRL Validation Defects in SEC 10-K Filings.** Manuscrito em preparação, 2026.

**Artigo base (verificado no PDF do projeto):**

SKRYPNYK, M.; IVANOVYCH, V. Integration of XBRL technology in public sector
financial reporting: implementation barriers and best practices. **Journal of
Applied Computer Science & Mathematics**, v. 20, n. 1 (40), p. 10–19, 2026.
ISSN 2066-4273 / eISSN 2066-3129. DOI: 10.4316/JACSM.202601002.

- Filiação dos autores: Chernivtsi Institute of Trade and Economics of State
  University of Trade and Economics, Ucrânia.
- ORCID do primeiro autor: 0000-0003-3597-6188.
- Arquivo local: `INTEGRATION OF XBRL TECHNOLOGY IN PUBLIC SECTOR.pdf` (10 p.).

---

## 2. Tipo de estudo

Estudo empírico observacional, transversal, de caracterização, com validação
instrumental. Não há comparação causal nem tratamento experimental: o objeto é
o artefato XBRL publicado, não o desempenho financeiro da empresa.

---

## 3. Problema e lacuna

- Formulários 10-K são publicados em XBRL e passam por validação automática
  (regras EFM da SEC, transformações Inline XBRL e regras DQC) antes de serem
  aceitos.
- Mesmo assim, alertas de validação permanecem nos documentos publicados.
- A literatura sobre adoção de XBRL descreve barreiras qualitativas, mas **não
  caracteriza quantitativamente** quais tipos de defeito residual aparecem e com
  que frequência.
- Lacuna: ausência de taxonomia aplicada e de medida de prevalência com
  confiabilidade verificada entre codificadores.

---

## 4. Objetivo (Goal–Question–Metric)

Analisar instâncias XBRL publicadas pela SEC, com o propósito de caracterização,
quanto à classe e à frequência de defeitos de validação, sob a perspectiva de
pesquisadores de engenharia de software empírica, no contexto de formulários
10-K.

---

## 5. Perguntas de pesquisa e hipóteses

| ID | Pergunta / Hipótese | Situação |
|---|---|---|
| RQ1 | Quais classes de defeito de validação são observadas? | Respondida: 8 classes observadas |
| RQ2 | Qual a prevalência absoluta e relativa de cada classe? | Respondida em dois níveis (ocorrência e filing) |
| RQ3 | A classificação tem concordância substancial entre dois codificadores? | Respondida: kappa = 0,918 |
| RQ4 | O Arelle produz resultados determinísticos? | Respondida: 99/100 pares equivalentes |
| H1 | Estrutural é a classe mais prevalente | Parcialmente sustentada |
| H2 | Estrutural + Tipo/Formato superam as demais | Não sustentada |
| H3 | Kappa ≥ 0,61 entre codificadores | Sustentada (0,918; IC 0,789–1,000) |
| H4 | Duas execuções produzem logs equivalentes | Sustentada (99/100) |

---

## 6. Método

### 6.1 Amostra

- **Fonte:** SEC Financial Statement Data Sets, submissions do formulário 10-K.
- **Piloto:** 2026-Q2; 570 filings elegíveis; 10 sorteados com seed `20261220`.
- **Amostra principal:** 2026-Q1; **4.262 filings elegíveis**; **100 sorteados**
  com a mesma seed; nenhuma substituição ou exclusão.
- **Integridade:** SHA-256 de cada pacote XBRL registrado no manifesto.

### 6.2 Instrumento

| Item | Valor |
|---|---|
| Validador | Arelle 2.45.3 |
| Linguagem / SO | Python 3.12.10, Windows 64-bit |
| Disclosure system | `efm-blocking` |
| Regras SEC | EFM v78 (26.3), plugin EFM 1.26.3 |
| Transformações | SEC Inline Transforms 19.2 |
| Regras de qualidade | Xule 3.0.30057 / DQCRT |
| Saída | log XML estruturado |

### 6.3 Procedimento

1. Seleção aleatória reproduzível com seed fixa, registrada em manifesto.
2. Duas execuções completas por filing (200 execuções na amostra principal).
3. Confirmação de ativação dos plugins **pelo próprio log**, não pelo exit code.
4. Normalização dos logs: ignorar `cid`, `time`, `duration`, `timestamp`,
   `elapsed`; normalizar caminhos; ordenar membros de propriedades com valor de
   conjunto e enumerações de conceitos dentro das mensagens.
5. Extração das ocorrências: desdobrar mensagens agrupadas por referência e
   deduplicar por `adsh + messageCode + conceito da regra + QName do fato +
   arquivo + linha + fragmento + contexto + unidade`.
6. Codificação independente por dois codificadores, no nível do `messageCode`.
7. Cálculo de kappa, adjudicação das divergências e aplicação das categorias a
   todas as ocorrências.

### 6.4 Unidade de análise e de confiabilidade

- **Unidade de análise:** ocorrência individual de fato ou de schema referenciada
  no log.
- **Unidade de confiabilidade:** tipo de mensagem (`messageCode`), porque a
  categoria é determinada pela regra. Isso evita pseudo-replicação: repetir a
  mesma regra centenas de vezes inflaria o kappa sem informar sobre o
  instrumento.
- **Justificativa empírica:** no piloto, cada código recebeu uma única categoria
  em todas as suas ocorrências.

### 6.5 Análise estatística

- Frequência absoluta e relativa por classe; prevalência por filing.
- **Bootstrap agrupado por filing** para as proporções de ocorrências, pois os
  códigos se concentram em poucos filings.
- Intervalo de Wilson para prevalência por filing.
- Kappa de Cohen com IC 95% por bootstrap.
- Verificação de independência: proporção de justificativas idênticas entre
  codificadores.

---

## 7. Resultados

### 7.1 Piloto (2026-Q2, 10 filings)

- 20 execuções; EFM, SEC Inline Transforms e Xule/DQCRT ativos em **20/20**.
- **10/10 pares** de logs equivalentes após normalização.
- 15 entradas warning/error desdobradas e deduplicadas em **198 observações**:
  184 fatos ocultos elegíveis para transformação, 6 fatos ocultos sem referência,
  6 usos de conceito depreciado, 1 ocorrência DQC de valor negativo e 1 erro de
  namespace no schema.

### 7.2 Amostra principal (2026-Q1, 100 filings)

- 200 execuções; exit code 0 em todas; plugins ativos em todas; atividade DQCRT
  registrada em **194/200** execuções (ausente em três filings).
- **Determinismo: 99/100** pares equivalentes. A única divergência (filing 87)
  é apenas a ordem das sentenças que listam membros dimensionais, com códigos,
  severidade e referências idênticos.
- **4.547 entradas** warning/error na primeira execução.
- Após desdobrar referências e deduplicar: **10.764 observações**
  (4.153 warnings e 6.611 errors), em **30 tipos de mensagem**.
- **96 filings** produziram ao menos uma observação.

**Códigos mais frequentes**

| Código | Ocorrências | % | Filings |
|---|---:|---:|---:|
| `EFM.6.05.42` (conceito depreciado) | 2.646 | 24,58% | 74 |
| `ix11.12.1.2:missingReferences` | 2.374 | 22,05% | 3 |
| `xbrldie:ExplicitMemberNotExplicitDimensionError` | 2.216 | 20,59% | 3 |
| `EFM.5.02.05.14.hidden-fact-eligible-for-transform` | 1.356 | 12,60% | 83 |
| `xbrldie:ExplicitMemberUndefinedQNameError` | 1.017 | 9,45% | 3 |
| `EFM.6.12.03` | 851 | 7,91% | 3 |
| `EFM.5.02.05.14.hidden-fact-not-referenced` | 121 | 1,12% | 13 |
| Outros 23 códigos | 183 | 1,70% | — |

### 7.3 Confiabilidade entre codificadores

- Dois codificadores: engenharia de software e contabilidade/auditoria.
- **28/30 códigos coincidiram** → 93,33% de concordância observada.
- **Kappa de Cohen = 0,918** (IC 95% 0,789–1,000); concordância esperada ao acaso
  = 0,184.
- **Zero justificativas idênticas** entre as planilhas → independência preservada.
- 2 divergências: `DQC.US.0015.5496` e `DQC.US.0099.9533`, ambas `CALCULO` (A)
  vs `REGRA_SEMANTICA` (B). Adjudicadas como `REGRA_SEMANTICA` pelas regras do
  guia; juntas representam 3 das 10.764 observações.

### 7.4 Distribuição final por classe

| Classe | Ocorrências | % | IC 95% | Filings | Prevalência | IC 95% |
|---|---:|---:|---|---:|---:|---|
| ESTRUTURA_SCHEMA | 3.380 | 31,40% | 0,40–40,71% | 9 | 9,38% | 5,01–16,87% |
| DIMENSIONAL | 3.233 | 30,04% | 0,00–43,58% | 3 | 3,12% | 1,07–8,79% |
| TAXONOMIA_CONCEITO | 2.648 | 24,60% | 10,50–63,32% | 75 | 78,12% | 68,86–85,22% |
| IXBRL_EXIBICAO | 1.477 | 13,72% | 5,41–37,84% | 83 | 86,46% | 78,20–91,91% |
| CALCULO | 11 | 0,10% | 0,00–0,45% | 3 | 3,12% | 1,07–8,79% |
| REGRA_SEMANTICA | 9 | 0,08% | 0,00–0,36% | 3 | 3,12% | 1,07–8,79% |
| CONSISTENCIA | 4 | 0,04% | 0,00–0,06% | 2 | 2,08% | 0,57–7,28% |
| TIPO_FORMATO | 2 | 0,02% | 0,00–0,10% | 1 | 1,04% | 0,18–5,67% |
| FORMULA, EXTENSAO, NAO_CLASSIFICAVEL | 0 | 0,00% | — | 0 | 0,00% | 0,00–3,85% |

---

## 8. Achados principais (o que o artigo defende)

1. **A métrica muda a conclusão.** Por ocorrência, `ESTRUTURA_SCHEMA` lidera
   (31,40%); por filing, `IXBRL_EXIBICAO` lidera (86,46%) e `ESTRUTURA_SCHEMA`
   aparece em só 9,38% dos filings.
2. **Concentração extrema.** Quatro códigos presentes em apenas três filings
   respondem por **6.458 observações (60,0% do total)**. Contar ocorrências
   descreve a anatomia de poucos emissores ruidosos; medir prevalência por
   filing descreve o alcance das regras na população.
3. **As regras com alcance populacional** são conceito depreciado (74 filings) e
   fatos ocultos (83 filings), não as que geram mais linhas de log.
4. **O validador é quase determinístico** quando artefatos mecânicos de ordenação
   são normalizados: 99/100.
5. **A taxonomia é aplicável com confiabilidade alta** (kappa 0,918) mesmo com
   codificadores de formações diferentes.

---

## 9. Contribuições declaradas

- Pipeline reprodutível de coleta, validação dupla e normalização.
- Procedimento de classificação auditável, com guia neutro, duas planilhas
  independentes, kappa e adjudicação documentada.
- Evidência de que frequência por ocorrência e prevalência por filing respondem
  perguntas diferentes sobre defeitos de validação XBRL.
- Distinção operacional entre "mensagem de log" e "observação referenciada".

---

## 10. Limitações e ameaças à validade

| Tipo | Ameaça | Mitigação declarada |
|---|---|---|
| Construção | Achados EFM/Xule são proxies de problemas acionados por regra, não defeitos contábeis | Definir defeito como falha de validação |
| Construção | Classificação no nível do código assume que uma regra descreve sempre o mesmo problema | Verificado no piloto; kappa alto |
| Interna | Dependência de versões (Arelle 2.45.3, EFM v78, plugins) | Commits e hashes no manifesto |
| Interna | Regras de normalização e deduplicação | Documentadas e testadas |
| Externa | Apenas 10-K, SEC, 2026-Q1 | Escopo declarado |
| Externa | Concentração em três filings afeta proporções por ocorrência | Bootstrap agrupado por filing |
| Conclusão | Kappa estimado em 30 códigos, não em 10.764 ocorrências | IC reportado; unidade justificada |
| Conclusão | Primeiro par de planilhas piloto tinha respostas reutilizadas | Descartado; confiabilidade medida na amostra principal |

---

## 11. Relação com o artigo base

### 11.1 O que o artigo base faz

Fichamento de Skrypnyk e Ivanovych (2026):

| Item | Descrição |
|---|---|
| Objetivo | Identificar barreiras à implementação de XBRL no setor público e sintetizar boas práticas |
| Método | Qualitativo: revisão de literatura + análise comparativa de casos |
| Corpus | 47 fontes identificadas, **28 incluídas**; recorte 2015–2025 com obras seminais anteriores |
| Bases | JSTOR, ScienceDirect, Emerald, Google Scholar |
| Casos | Governo federal dos EUA, Estados-membros da UE, governos estaduais da Austrália |
| Análise | Análise temática com comparação entre casos |
| Resultado | Taxonomia de 4 dimensões de barreiras |

**As quatro dimensões de barreiras:**

1. **Técnicas** — complexidade da taxonomia, integração com sistemas legados
   (FMIS), qualidade e validação dos dados.
2. **Organizacionais** — resistência à mudança, desconhecimento da tecnologia,
   alocação insuficiente de recursos, falta de patrocínio executivo.
3. **Institucionais/regulatórias** — governança fragmentada, ausência de mandato
   claro, falta de harmonização nacional/internacional, pouco engajamento com
   organismos normatizadores.
4. **Recursos** — restrições de contratação e de orçamento no setor público.

**Achados adicionais relevantes:**

- Adoção significativa exige **3 a 5 anos** do início até a estabilidade
  operacional.
- **Liderança sustentada** é crítica; trocas de patrocinador interrompem o
  avanço.
- Contexto institucional (mandato, harmonização, coordenação) pesa mais que
  capacidade técnica isolada.
- Modelos de aceitação de tecnologia do setor privado não se transferem
  diretamente ao setor público.
- Cópia literal de soluções de outra jurisdição tende a falhar.

### 11.2 Onde este estudo se conecta

- **Ponto de contato direto:** o artigo base afirma que "garantir acurácia,
  completude e consistência dos dados tagueados exige protocolos robustos de
  validação e processos de garantia de qualidade", tratando validação como
  desafio contínuo. Este estudo **mede** exatamente esse fenômeno: quantos
  achados de validação sobrevivem em filings publicados e de que tipo são.
- **Relação lógica:** o artigo base explica **por que** as organizações têm
  dificuldade de adotar o padrão; este estudo mede **o que** os artefatos
  resultantes contêm depois que a adoção ocorreu. São complementares, não
  concorrentes.
- **Reforço empírico:** a concentração extrema (3 filings com 60% das
  observações) é consistente com a barreira de "qualidade de dados" do artigo
  base, mas acrescenta um detalhe que a literatura qualitativa não captura: o
  problema não é difuso, é concentrado em poucos emissores.

### 11.3 O que este estudo NÃO pode afirmar sobre o artigo base

- **Não há teste de causalidade.** Não se afirma que defeitos residuais causam
  baixa adoção, nem o inverso.
- **Objetos diferentes.** O artigo base trata do **setor público**; este estudo
  trata de **emissores privados registrados na SEC**. A comparação é de
  mecanismo, não de população.
- **Métodos incomensuráveis.** Um é qualitativo-documental; o outro é
  quantitativo-observacional. Não se compara "resultados", mas contribuições.
- **Não se afirma revisão sistemática.** Este estudo não executou busca
  sistemática; a revisão de literatura é narrativa e ancorada no artigo base.

### 11.4 Lacuna declarada

O artigo base **não quantifica** defeitos residuais: não informa classes, não
informa frequências, não mede confiabilidade de classificação e não testa
determinismo do validador. É essa lacuna — de medição, não de compreensão — que
o presente estudo preenche.

---

## 12. Pendências do manuscrito

| Seção | Situação |
|---|---|
| Abstract | Escrito |
| 1. Introduction | Escrita (contexto, lacuna, RQs, contribuições) |
| 2. Related Work | Escrita em 5 subseções, com citação do artigo base e de 9 obras de sua lista |
| 3. Method | Escrito |
| 4. Results | Escrito |
| 5. Discussion | Escrito; ampliar comparação com a literatura |
| 6. Threats | Escrito |
| 7. Reproducibility | Escrita |
| 8. Conclusion | Escrita |
| Referências | 11 entradas verificadas; faltam fontes técnicas (Arelle, EFM, DQC) |
| Formatação | Definir evento/periódico e template |
| Financiamento | [PREENCHER] |

---

## 13. Frases-chave para citação interna

- "The class that dominates the observation count is not the class that
  dominates the filings."
- "Four codes present in three filings are responsible for 6,458 observations,
  which is 60.0% of the total."
- "Reporting only occurrence shares would describe the anatomy of a few very
  noisy filings; reporting only filing prevalence would hide how often each rule
  fires."
- "The validator itself is nearly deterministic once mechanical ordering
  artefacts are normalized."

---

## 14. Evidências no repositório

| Evidência | Arquivo |
|---|---|
| Manifesto da amostra principal (100 filings, 200 logs, hashes) | `amostra_principal_SEC/manifest.json` |
| Manifesto do piloto | `piloto_SEC/manifest.json` |
| Resultados por classe | `amostra_principal_SEC/resultados_amostra_principal.json` |
| Concordância entre codificadores | `amostra_principal_SEC/analise_concordancia_codigos.json` |
| Planilhas A, B e adjudicada | `amostra_principal_SEC/coding_main_codes_*.csv` |
| Guia de codificação | `Guia_Codificador_XBRL_v0.1.md` |
| Protocolo experimental | `Protocolo_XBRL_v0.1.md` |
| Pipeline de coleta | `Executar_Piloto_SEC.py` |
| Análise estatística | `Analisar_Codificacoes_XBRL.py` |
| Testes automatizados | `test_*.py` (23 testes) |
