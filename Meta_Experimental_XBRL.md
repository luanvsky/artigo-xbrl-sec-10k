# Meta Experimental — Documento-fonte

**Disciplina:** PROCC0094 — Engenharia de Software Experimental (Turma 01, 2026.2)
**Professor:** Dr. Methanias Colaço Júnior
**Atividade 1 — "Meta Experimental"** · entrega em PDF · **prazo 30/09** · apresentação de 10 min
**Aluno:** Victor Cesar Santos de Melo — Mestrado em Ciência da Computação (UFS)
**Tema:** Mineração de defeitos em relatórios XBRL: uma análise empírica de padrões de erro em diferentes jurisdições
**Versão:** 1.0 — 28/09/2026

> **Como usar este documento.** A Seção 1 é o núcleo: responde, na ordem, os seis itens do checklist do professor mais "como vou validar" e "meu primeiro piloto". Isso é o que precisa virar PDF. A Seção 2 é material de apoio para a arguição de 10 minutos — **não é para entregar**, é para você ter resposta pronta. Os pontos marcados **[DECIDIR]** dependem de você.

---

## 1. O núcleo — os seis itens do professor

### 1.1 Meu objeto de análise — o que será estudado

**O objeto é o artefato de software, não o dado contábil.**

Esta distinção é o que situa o trabalho em Engenharia de Software Experimental e não em Contabilidade ou Finanças. O que se estuda:

| Camada | O que é | Papel no estudo |
|---|---|---|
| **Instância XBRL** | Documento XML/XHTML que codifica um relatório financeiro contra uma taxonomia | **O artefato sob análise** — análogo ao código sob teste |
| **Taxonomia e extensões** | Esquema que define os conceitos; extensões são conceitos criados pelo próprio emissor | **Parte da estrutura do artefato** |
| **Regra de validação** | Asserção formal (obrigatoriedade, tipo, cálculo, fórmula, dimensão) | **A especificação** — o contrato que o artefato deve satisfazer |
| **Defeito de validação** | Violação de uma regra por uma instância publicada | **A unidade de observação** — o "defeito de software" |
| **Relatório de validação** | Saída estruturada do validador | **O instrumento de medição** |

**Enquadramento em uma frase:** uma instância XBRL é um artefato declarativo que declara fatos sobre um domínio e é governado por conjuntos de regras formais; um defeito de validação é uma inconsistência entre o artefato declarado e a especificação vigente. **O estudo trata defeitos de validação de XBRL como defeitos de software, e mede-os.**

*(Esta é uma analogia de enquadramento, não uma equivalência formal. Declare-a como analogia na apresentação — ver §2.4.)*

**Objeto = produto.** O que se caracteriza é uma **população de artefatos publicados** e seus defeitos. O *processo* de validação é o meio de medição, não o objeto. Se o professor insistir que "processo" também está em jogo, a resposta honesta está em §2.4.

---

### 1.2 Qual a finalidade do estudo

O professor ofereceu o binômio **Caracterizar? Avaliar?** A resposta correta é uma **primazia**, não uma lista.

> **Primazia: CARACTERIZAR.**
> O estudo descreve e classifica — que tipos de defeito existem, com que frequência relativa, distribuídos como. É um estudo **descritivo/exploratório** cujo produto é uma **taxonomia** e um **perfil de prevalência**.
>
> **Secundariamente: AVALIAR**, em sentido estrito e restrito — comparar o perfil de prevalência de defeitos **entre jurisdições**, sob um desenho que neutralize a diferença de conjuntos de regras (ver §1.6 e §2.1).

**O que o estudo NÃO avalia:** não avalia a *qualidade* do relatório financeiro, não avalia a empresa, não avalia a materialidade do erro para o mercado, não avalia se o número contábil está certo. **Avalia conformidade sintática e semântica contra a especificação.**

**Justificativa da primazia (use isto na apresentação):** caracterizar antes de avaliar é a ordem metodológica correta quando não existe taxonomia consolidada para a população estudada. Sem taxonomia, qualquer comparação entre jurisdições compararia categorias que os pesquisadores acabaram de inventar — a comparação seria um artefato do instrumento, não um achado. Primeiro se estabelece **o que** existe; depois se compara.

---

### 1.3 Foco — variáveis de interesse

A proposta original tinha **sobreposição de dimensões**: "Tipo de defeito", "Gravidade" e "Causa-raiz" foram listadas como variáveis independentes, mas na prática são **dimensões do mesmo construto** e se confundem. Separar isso é o primeiro ajuste técnico.

#### Variável dependente (o que se mede)

| # | Variável | Tipo | Operacionalização | Escala |
|---|---|---|---|---|
| **VD1** | **Prevalência de defeito** | Quantitativa discreta | nº de defeitos ÷ nº de fatos da instância | razão |
| **VD2** | **Ocorrência binária de defeito** | Qualitativa dicotômica | instância tem ≥1 defeito? | nominal |
| **VD3** | **Classe de defeito** | Qualitativa nominal | categoria na taxonomia (§1.3.2) | nominal |
| **VD4** | **Gravidade** | Qualitativa ordinal | erro *vs.* aviso, conforme o validador | ordinal |

**Por que VD1 é "por fato" e não "por arquivo":** relatórios maiores têm mais fatos e, trivialmente, mais oportunidades de defeito. Contar defeitos por arquivo confundiria **tamanho** com **qualidade** — um relatório grande e íntegro pareceria pior que um pequeno e defeituoso. Normalizar pelo tamanho é o que torna as instâncias comparáveis.

#### Variáveis independentes / fatores (o que se observa ou manipula)

| # | Fator | Tipo | Níveis | Papel |
|---|---|---|---|---|
| **FI1** | **Jurisdição / programa de validação** | Nominal | SEC-EFM, ESMA-ESEF, HMRC | **Fator principal** |
| **FI2** | **Período** | Ordinal | trimestre/ano | Tendência temporal |
| **FI3** | **Uso de extensões** | Quantitativa | nº de extensões ÷ nº de conceitos | Covariável |
| **FI4** | **Setor** | Nominal | classificação setorial do emissor | Covariável |
| **FI5** | **Versão da taxonomia** | Nominal | ex.: 2023, 2024, 2025 | Covariável |
| **FI6** | **Tamanho do relatório** | Quantitativa | nº de fatos | **Controle** — usado para normalizar VD1 |

#### 1.3.2 Esboço da taxonomia — **duas dimensões ortogonais**

A correção conceitual mais importante: **Classe** (o que a regra verifica) e **Causa** (por que o emissor falhou) são dimensões distintas de um mesmo defeito. Um defeito de cálculo pode ter causa "mapeamento errado" ou causa "dado ausente". Tratá-las como uma lista única produz categorias mutuamente sobrepostas e impede a contagem. São **duas colunas**, não uma lista de seis.

| **Dimensão A — Classe** (o que a regra verifica) | Definição operacional |
|---|---|
| **A1. Estrutural** | Elemento obrigatório ausente, fora de ordem, contexto ou unidade inválidos, estrutura do documento |
| **A2. Tipo de dado** | Valor incompatível com o tipo declarado (monetário, data, string, booleano) |
| **A3. Cálculo** | Violação de relação de soma/subtração entre conceitos (linkbase `calculation`) |
| **A4. Fórmula** | Violação de asserção da especificação XBRL Formula |
| **A5. Dimensional** | Uso indevido de eixos/membros, combinações proibidas de dimensões |
| **A6. Extensão / modelagem** | Extensão desnecessária, âncora ausente, extensão que replica conceito-padrão |
| **A7. Consistência factual** | Mesmo conceito com valores conflitantes, fatos duplicados |

| **Dimensão B — Causa-raiz** (por que falhou) | Definição operacional |
|---|---|
| **B1. Mapeamento** | Conceito-padrão errado escolhido para o fato econômico |
| **B2. Ausência de dado** | Informação não coletada na origem, mas exigida |
| **B3. Erro de preparação** | Falha do software de preparação/ETL do emissor |
| **B4. Extensão indevida** | O emissor criou conceito próprio onde havia padrão aplicável |
| **B5. Desatualização de versão** | Taxonomia ou regra alterada no período, artefato não acompanhou |
| **B6. Ambiguidade de especificação** | A regra é ambígua ou o próprio validador diverge |

> **Consequência metodológica crucial.** A causa-raiz (**B**) **não é observável na saída do validador**. O validador diz *que* a regra foi violada (classe A) e *qual* regra; ele não diz *por quê*. Portanto: **a Dimensão B não pode ser obtida automaticamente** — ela requer julgamento humano sobre o contexto do fato. Isso rebaixa metade da ambição original e precisa ser dito com clareza. Duas saídas honestas:
>
> 1. **Piloto (recomendado):** reportar **apenas a Dimensão A** (automatizável, alta confiabilidade), e tratar B como estudo qualitativo de acompanhamento, sobre uma subamostra, com dois codificadores.
> 2. **Se A e B entrarem juntas:** B só em subamostra anotada, com medida de concordância entre codificadores (κ de Cohen) reportada — nunca rotulada silenciosamente pelo próprio pesquisador.

---

### 1.4 Perspectiva — ponto de vista

**Engenharia de Software Experimental.** Quem usa o resultado:

| Ator | Para que serve |
|---|---|
| **Pesquisador em ES empírica** | Objeto de replicação: taxonomia + pipeline + dados públicos |
| **Regulador** | Priorizar regras e esforço de orientação onde a violação é mais prevalente |
| **Desenvolvedor de software de preparação de relatórios** | Onde o ferramental erra sistematicamente — vira requisito de teste |
| **Auditor** | Triagem: quais classes de defeito concentram risco |

**Posição do pesquisador:** externo ao processo de produção dos relatórios. Não se tem acesso ao emissor, ao seu ferramental, nem à sua intenção. **O estudo é não-intrusivo e observacional** — mede artefatos publicados, não intervém. Isso tem consequência direta nas ameaças à validade (§2.1, risco R2).

---

### 1.5 Ambiente — em que contexto

**Instâncias XBRL publicadas em bases regulatórias públicas, validadas localmente e de forma reprodutível.**

#### O instrumento: Arelle

O **Arelle** é um processador XBRL de código aberto, certificado pela XBRL International como **Validating Processor**, e — este é o ponto decisivo — **distribui os conjuntos de regras dos programas de reporte** para as jurisdições-alvo:

| Programa | Jurisdição | `--disclosureSystem` (verificado) |
|---|---|---|
| **EFM** (Edgar Filer Manual) — **estrito** | EUA — SEC | `efm` (=`efm-strict`) |
| EFM — pragmático / liberal | EUA — SEC | `efm-blocking` (pragmático) · `efm-nonblocking` (liberal) |
| **ESEF** (European Single Electronic Format) | UE — ESMA | `esef` (=`ESEF-2025`) · `esef-2021`…`esef-2024` |
| **HMRC** (Joint Filing Validation Checks) | Reino Unido | `hmrc` |
| Japan FSA | Japão | `fsa` |
| IFRS-Example | exemplo | `ifrs` |
| SBR-NL | Países Baixos | `sbr-nl` |
| *(demais: CIPC, FERC, EBA, EDINET, ROS, PRH, IRD, DBA)* | — | presentes no pacote |

Fontes: [documentação do Arelle](https://arelle.readthedocs.io/en/latest/) · [plugins de validação](https://arelle.readthedocs.io/en/latest/plugins/popular/validation.html) · [ESEF](https://arelle.readthedocs.io/en/latest/esef.html)

> **Verificado localmente, não presumido.** Instalei o Arelle **2.45.3** e li os nomes **diretamente dos arquivos de configuração do pacote**: `config/disclosuresystems.xml` (EFM e HMRC) e `plugin/validate/ESEF/resources/config.xml` (ESEF). Os conjuntos existem e estão prontos — **não é preciso escrever regra de validação nenhuma**.

> ⚠️ **Decisão de desenho que isso expõe — não passe batido por ela.** O SEC oferece o EFM em **quatro níveis de rigor** (`efm-strict`, `efm-pragmatic`, `efm-liberal`, e variantes "all years"). **A escolha do nível rigorosidade altera a contagem de defeitos por construção.** Um estudo que rode `efm-strict` e compare com ESEF está comparando **o conjunto de regras mais exigente do SEC** com o ESEF — não "EUA contra UE". Isso é o risco **R1** em estado puro, e a mitigação é: **fixar `efm-blocking` (pragmático) como linha de base declarada**, rodar `efm-strict` como análise de sensibilidade, e **reportar os dois**. Se a conclusão mudar entre os dois níveis, *isso* é o achado — e um achado metodológico forte.

**Por que isso resolve o problema central da proposta.** A ambição de comparar jurisdições parecia depender de os reguladores publicarem seus relatórios de validação — o que não é garantido, nem uniforme, nem estável. Com o Arelle, **a medição deixa de depender do regulador**: baixa-se a instância pública, roda-se o validador com o conjunto de regras daquela jurisdição, e a saída é gerada localmente. Isso traz três ganhos que valem a apresentação inteira:

- **Reprodutibilidade** — mesma versão do Arelle + mesma instância ⇒ mesma saída, auditável por terceiros;
- **Uniformidade de medição** — o **mesmo motor** mede todas as jurisdições; a variação observada não é variação de ferramenta;
- **Independência de acesso institucional** — só se exige que a instância seja pública.

#### Fontes de dados públicas

| Jurisdição | Fonte | Forma de acesso |
|---|---|---|
| **EUA — SEC** | Financial Statement Data Sets (trimestral) e EDGAR | bulk, arquivo por trimestre — [data.sec.gov / SEC](https://www.sec.gov/data/financial-statements/aqfs.pdf) |
| **UE — ESMA** | Filings ESEF publicados pelas entidades | público |
| **RU — Companies House** | Contas anuais em iXBRL | bulk + API pública |
| FDIC | Call Reports | via [xbrl.us](https://xbrl.us/home/priorities/filers/fdic-reporting/) |

**Recomendação de escopo:** **SEC como jurisdição primária** — é a que oferece *bulk download* estruturado por trimestre, o que torna a amostragem **declarável e reproduzível**. ESMA e Companies House entram como **comparação exploratória**, não como base do desenho. FDIC sai do escopo ou fica como trabalho futuro (não há conjunto de regras próprio no Arelle).

**Ambiente computacional:** Python 3.x; Arelle **2.45.3** (**versão fixada e registrada** — verificada nesta análise); `lxml`/`pandas` para *parsing* e agregação. Máquina única, para que a comparação entre lotes seja válida. *(Você já tem esse hábito do outro trabalho — registre a versão do Arelle como registraria um commit.)*

---

### 1.6 Como poderei validar meu trabalho

Seis frentes, da mais forte para a mais fraca:

| # | Frente | O que estabelece |
|---|---|---|
| **1** | **Determinismo do instrumento** — validar a mesma instância 2× e comparar as saídas byte a byte | Que o instrumento de medição é estável. Se não for, nenhum resultado posterior é interpretável |
| **2** | **Concordância entre codificadores** — 2 codificadores classificam uma subamostra de defeitos; reportar **κ de Cohen** | Confiabilidade da taxonomia. Sem isso, a taxonomia é opinião de um autor |
| **3** | **Triangulação entre jurisdições** — mesma taxonomia, mesmo motor, jurisdições distintas | Robustez do padrão observado |
| **4** | **Confronto com a literatura** — comparar as classes mais prevalentes com estudos existentes de qualidade de XBRL/ESEF | Validade de constructo das categorias |
| **5** | **Reprodutibilidade aberta** — scripts, versões, sementes, critérios de classificação e *hash* das instâncias publicados | Auditoria por terceiros |
| **6** | **Transparência negativa** — declarar o que **não** se pode concluir (ver §2.1) | Credibilidade; o professor valoriza isso |

**Nota sobre a frente 1.** O Arelle historicamente **não retorna código de saída refletindo o status da validação** na linha de comando ([issue #720](https://github.com/Arelle/Arelle/issues/720)) — ou seja, **não confie no `exit code` como sinal de sucesso/falha**. A leitura deve ser feita sobre o **log estruturado** (`--logFile`, com saída XML — há handler dedicado para isso na API do Arelle). Isso é um detalhe de implementação com consequência metodológica: **o instrumento deve ser lido pela sua saída estruturada, não pelo seu status de processo.**

---

### 1.7 Meu primeiro estudo piloto — a proposta

> **Princípio que organiza este piloto.** O piloto não existe para produzir resultados sobre XBRL. Existe para **derrubar, o mais cedo possível, as hipóteses das quais todo o resto depende**: que o defeito é mensurável de forma estável, que a taxonomia é aplicável, e que as classes são reconhecíveis na saída real do validador. Se qualquer uma cair, é melhor cair agora do que em novembro.

#### Pergunta do piloto

> *É possível medir defeitos de validação em instâncias XBRL publicadas de forma **estável, classificável e reprodutível**, e qual é o perfil de prevalência por classe em uma amostra da SEC?*

#### Desenho

| Elemento | Definição |
|---|---|
| **Jurisdição** | SEC (EUA) apenas |
| **Período** | 1 trimestre, 1 ano fiscal |
| **Amostra** | 50–100 formulários 10-K com XBRL, do *Financial Statement Data Sets* |
| **Critério de inclusão** | instância processável pelo Arelle sem erro fatal de *parsing* |
| **Instrumento** | Arelle **2.45.3**, **versão fixada**, plugin de disclosure system EFM |
| **Unidade de análise** | o defeito (ocorrência), agregado por instância |
| **Codificação** | 2 codificadores, subamostra de ~100 defeitos |

#### Fases — na ordem, com o critério de decisão de cada uma

| Fase | O que fazer | **Critério de decisão** |
|---|---|---|
| **0. Instrumentação** | Rodar Arelle sobre 3–5 instâncias; inspecionar a saída estruturada | Parcialmente **já verificado**: o código de regra é campo de primeira classe (`%(messageCode)s`) e os conjuntos de regras EFM/ESEF/HMRC existem no pacote. Falta confirmar a leitura ponta a ponta e o comportamento *offline* |
| **1. Determinismo** | Validar 10 instâncias 2×; comparar | Saídas idênticas? Se não, quantificar o ruído **antes** de qualquer contagem |
| **2. Montagem da amostra** | Baixar e organizar o trimestre; registrar *hashes* | Amostra reproduzível por terceiros? |
| **3. Calibração da taxonomia** | Codificar manualmente ~100 defeitos contra o esboço §1.3.2 | As 7 classes (A1–A7) **existem** na saída real? Sobra categoria "outros"? Duas classes se confundem? **Revisar a taxonomia aqui — este é o produto real do piloto** |
| **4. Concordância** | 2º codificador na mesma subamostra; κ de Cohen | **κ ≥ 0,61** (substancial): taxonomia utilizável. **κ 0,41–0,60** (moderada): fundir as classes conflitantes. **κ < 0,41**: a taxonomia não sobrevive — redesenhar |
| **5. Execução** | Aplicar o mapeamento a toda a amostra | Primeiro resultado descritivo: prevalência por classe (VD1), por gravidade (VD4) |
| **6. Leitura crítica** | Escrever o que os dados **não** mostram | A seção de ameaças à validade começa aqui, não no fim |

#### Resultados esperados — e o que cada um significa

| Resultado | Se der certo | Se der errado |
|---|---|---|
| Saída do Arelle parseável com código de regra | Taxonomia mapeável automaticamente | Taxonomia exige NLP/classificador → escopo muda |
| Validações repetidas idênticas | Medição confiável | Reportar ruído do instrumento como limitação |
| κ ≥ 0,61 nas classes | Taxonomia com respaldo empírico | Fundir/redesenhar classes — **isto ainda é um resultado publicável** |
| Prevalência concentrada em poucas classes | Achado forte: o esforço de melhoria é localizado | Distribuição difusa também é achado |

> **Compromisso de honestidade (o professor vai gostar).** O piloto é desenhado para que **um resultado negativo seja informativo**. "A taxonomia inicial não se sustentou: as classes A3 e A5 se confundem na saída do validador, κ = 0,38" é um **achado**, não um fracasso. Isso é a diferença entre um estudo e uma demonstração.

#### O que o piloto deliberadamente NÃO faz

Comparação entre jurisdições · série temporal · causa-raiz (Dimensão B) · classificador automático · análise por setor. **São trabalho futuro, e o corte tem de ser explícito.**

---

### 1.8 Instrumentação

### Validador
Utilizamos o **Arelle 2.45.3** (processador XBRL certificado pela XBRL International) com os conjuntos de regras oficiais: **EFM** (SEC), **ESEF** (UE/ESMA) e **HMRC** (Reino Unido).

### Dataset
**SEC Financial Statement Data Sets** (trimestre Q3 2024), disponível publicamente em bulk download via SEC.gov.
Amostra: N instâncias 10-K/10-Q processáveis pelo Arelle (filtro: parsing bem-sucedido).

### Taxonomia de defeitos (6 classes)
| Classe | Descrição |
|--------|-----------|
| Estrutural | Elemento obrigatório ausente, contexto/unidade inválidos, estrutura do documento |
| Tipo de dado | Valor incompatível com o tipo declarado (monetário, data, string, booleano) |
| Cálculo | Violação de relações de soma/subtração entre conceitos (linkbase `calculation`) |
| Fórmula | Violação de asserções da especificação XBRL Formula |
| Dimensional | Uso indevido de eixos/membros, combinações proibidas de dimensões |
| Extensão / modelagem | Extensão desnecessária, âncora ausente, extensão que replica conceito-padrão |

### Codificação e Confiabilidade
- **2 codificadores independentes** classificam defeitos em subamostra (~100 defeitos)
- **κ de Cohen** entre codificadores (alvo ≥ 0.61 = substancial)
- **Arelle** como terceiro "codificador" automatizado → κ Arelle vs. Humano (alvo ≥ 0.41)

### Métricas e Análise
| Métrica | Método | Critério de Sucesso |
|---------|--------|---------------------|
| κ de Cohen (inter-rater) | Bootstrap 1000 reamostras | κ ≥ 0.61 (substancial) |
| κ Arelle vs. Humano | Bootstrap 1000 reamostras | κ ≥ 0.41 (moderado) |
| Prevalência por classe | Friedman + Nemenyi | Ordem: Estrutural > Tipo > Extensão |
| Taxa defeitos/fato | IC 95% Wilson | < 1% (limite superior IC < 2%) |

---

### 2.1 Os quatro riscos que o professor provavelmente vai levantar

#### R1 — A comparação entre jurisdições pode medir o regulador, não a qualidade

**O risco.** "Jurisdição" **não é uma variável limpa**. SEC, ESMA e HMRC rodam **conjuntos de regras diferentes** — não são o mesmo teste aplicado a populações diferentes. Um país com mais regras, ou regras mais estritas, exibirá mais defeitos **por construção**. Concluir "a jurisdição X tem relatórios piores" seria uma inferência inválida: a diferença pode ser integralmente do **instrumento**, não do **artefato**.

**Resposta pronta.** Diga que este é o risco de **validade de constructo** número um do trabalho, e que a mitigação é a seguinte:

1. **Comparar apenas classes presentes em todos os conjuntos de regras** (o núcleo comum — tipicamente A1–A5, que derivam da especificação XBRL, não do programa). Extensão e modelagem (A6) são **específicas de programa** e devem ser comparadas à parte, ou não comparadas.
2. **Tratar o conjunto de regras como fator explícito**, nunca como pano de fundo.
3. **Nunca reportar um ranking único de jurisdições.** Reportar perfil **por classe**, com a ressalva anexada.

#### R2 — O defeito medido não é o defeito que o regulador viu

**O risco.** Uma instância publicada no EDGAR **já passou** pelo validador do regulador. Se o regulador rejeita o que falha, a população publicada é **enviesada para a conformidade**: estamos medindo a cauda que sobreviveu ao filtro. E o EDGAR não traz, de forma pública e registrada, "quais erros o sistema da SEC apontou" — traz o documento aceito.

**Consequência a declarar sem rodeios:**

> O que se mede é o **perfil de defeito das instâncias aceitas**, não a população de defeitos submetidos. O estudo caracteriza a conformidade **residual** — o que passa pelo filtro regulatório e ainda assim viola regras.

**Por que isso não invalida o trabalho.** A pergunta "que defeitos sobrevivem à validação do regulador e chegam ao repositório público?" é uma **pergunta legítima e importante** — é o dado que o consumidor final efetivamente consome. Basta **não** formular o objetivo como "medir a qualidade dos relatórios" (população inteira), e sim como "medir a conformidade das instâncias publicadas" (população observável). **A correção é de formulação, e é obrigatória.**

#### R3 — Um único codificador não estabelece confiabilidade

**O risco.** Se você classifica sozinho, κ é indefinido. "Validação manual pelo próprio pesquisador" (como constava na proposta) é um **ponto único de falha**: as categorias podem ser perfeitamente consistentes com a sua cabeça e irreproduzíveis para qualquer outra pessoa. Sem confiabilidade, a taxonomia não é um instrumento — é uma narrativa.

**Resposta pronta.** Dois codificadores na subamostra, κ de Cohen reportado, e o critério de decisão da Fase 4 (§1.7) declarado **antes** de ver os dados. Colega de programa serve como segundo codificador. Se κ for baixo, isso **é** o achado — e vira a contribuição metodológica do artigo.

#### R4 — Escopo maior que o semestre

**O risco.** 4 perguntas de pesquisa + 5 objetivos específicos + 4 jurisdições + série temporal + classificador automático. Isso é uma dissertação, não o artigo da disciplina. O sintoma clássico é chegar em novembro com coleta pela metade e nada redigido.

**Resposta pronta.** Declare o corte você mesmo, antes que ele seja imposto:

| | Dentro do artigo | Trabalho futuro / dissertação |
|---|---|---|
| Preguntas | QR1 (tipos mais frequentes) | QR2, QR3, QR4 |
| Jurisdições | SEC | ESMA, Companies House, FDIC |
| Tempo | 1 trimestre | série histórica |
| Causa-raiz | — | Dimensão B |
| Classificador | mapeamento determinístico | classificador treinado |

**Uma pergunta bem respondida vale mais que quatro mal respondidas.** O corte explícito demonstra maturidade metodológica — e é o que o professor procura em "meta experimental".

#### R5 (bônus) — "Análise empírica" está sendo usada no sentido forte?

Vale antecipar: o título diz "análise empírica". O trabalho **é** empírico no sentido de que observa artefatos reais e mede. Mas **não é um experimento controlado** — não há tratamento, não há grupo de controle, não há aleatorização. É um **estudo observacional / levantamento empírico (empirical survey / observational study)**. Na taxonomia de Wohlin, isso é um estudo observacional, não um experimento. **Diga isso espontaneamente** na apresentação: mostrar que você sabe onde o seu desenho se situa na taxonomia vale mais que deixar o professor apontar.

**Contrapartida prática:** o desenho **permite** um componente quase-experimental — se a amostra cobrir o período de mudança de versão de taxonomia (FI5), é possível comparar antes/depois. Isso eleva o trabalho na taxonomia e é barato de acrescentar, **se** as datas se alinharem. Vale investigar — mas **não** prometer antes de verificar.

---

### 2.2 Riscos técnicos — dois já verificados

**Já retirados nesta análise** (instalei o Arelle 2.45.3 e inspecionei o pacote):

| # | Risco | Situação | Evidência |
|---|---|---|---|
| **T1** | A saída do validador não exporia **código de regra** de forma parseável | ✅ **RETIRADO** | O formato de log padrão do Arelle é `"[%(messageCode)s] %(message)s - %(file)s"` — o **código da regra é campo de primeira classe**; a gravidade vem de `--logLevel`. O log pode ser gravado em XML |
| **T2** | Os conjuntos de regras por jurisdição não existiriam no pacote | ✅ **RETIRADO** | `plugin/validate/` contém `ESEF`, `UK` (HMRC), `EBA`, `CIPC`, `FERC`, `EDINET`, `NL`, `ROS`, `PRH`, `IRD`, `DBA` |

**Permanecem em aberto** — verificar na Fase 0:

| # | Risco | Verificação | Se falhar |
|---|---|---|---|
| **T3** | O Arelle baixa **taxonomias externas**; em lote isso é lento e pode falhar | Testar em modo *offline* com pacote de taxonomia pré-baixado | *Cache* local de taxonomias na Fase 2 |
| **T4** | A validação EFM **não é** "rodar e pronto" — exige parâmetros, sistema de disclosure correto e a versão certa do manual | Ler a [documentação de linha de comando](https://arelle.readthedocs.io/en/latest/command_line.html); validar 3 instâncias de controle | Orçar 2–3 dias de instrumentação |
| **T5** | **Não confiar no `exit code`** como indicador de validação | Confirmar o comportamento na versão 2.45.3 | Ler sempre o log estruturado, nunca o status do processo ([issue #720](https://github.com/Arelle/Arelle/issues/720)) |

*(A Fase 0 do piloto existe justamente para transformar T3–T5 de suposição em fato.)*

---

### 2.3 Ajustes sugeridos na proposta original — resumo

| # | Onde | Problema | Correção |
|---|---|---|---|
| 1 | §4 "Objeto" | Lista artefato + processo + produto como **três** objetos | Objeto é o **artefato**; processo é o meio; produto é o **resultado** |
| 2 | §6 "Finalidade" | Caracterizar **e** avaliar **e** propor — três finalidades | **Primazia: caracterizar.** Avaliar só no sentido restrito de comparação entre jurisdições |
| 3 | §7 "Foco" | "Tipo", "Gravidade" e "Causa-raiz" como variáveis independentes sobrepostas | VD (prev., ocorrência, classe, gravidade) × FI (jurisdição, período, extensões, setor, versão, tamanho). Tipo e causa-raiz viram **duas dimensões da mesma taxonomia** (§1.3.2) |
| 4 | §7 "Frequência" | "Número de ocorrências por tipo" — confunde tamanho com qualidade | Normalizar: **defeitos por fato** |
| 5 | §3 QR4 | "Classificar automaticamente" — **não é pergunta de pesquisa**, é engenharia | Ou sai do escopo, ou vira **validação do instrumento** (κ) |
| 6 | §10.3 | "Validação manual pelo próprio pesquisador" | **Dois codificadores + κ** |
| 7 | §9 "Ambiente" | 4 jurisdições como se fossem comparáveis de imediato | SEC primária; demais exploratórias; **FDIC fora** (sem regras no Arelle) |
| 8 | §5 | 5 objetivos específicos no semestre | 2 no artigo; 3 como trabalho futuro |
| 9 | §11 "Piloto" | Piloto é "mini-versão do estudo" (baixar, rodar, comparar) | Piloto **testa as premissas** (determinismo, taxonomia, κ) antes de medir em escala |
| 10 | §8 "Perspectiva" | Só descreve a área | Declarar também a **posição** do pesquisador (externo, não-intrusivo) e o que decorre disso |

---

### 2.4 Perguntas prováveis do professor, e respostas curtas

**"Isso é Engenharia de Software ou é Contabilidade?"**
O objeto é um artefato de software — documento estruturado, governado por esquema e regras formais — e o defeito é uma violação de especificação. É análise de defeitos em artefatos de software. O domínio é financeiro; o **método e o objeto** são de ES empírica. A analogia com "código sob teste" é de enquadramento, e eu a declaro como analogia.

**"Por que não SICONFI / Brasil?"**
Três razões, nesta ordem: (i) **reprodutibilidade** — bases internacionais têm acesso público e bulk, e um terceiro pode refazer; (ii) **comparabilidade** — permite o eixo entre jurisdições, que é a contribuição; (iii) **independência de acesso institucional** — o estudo não trava por credencial. E há uma razão de escopo: um estudo restrito a uma jurisdição não sustenta a pergunta sobre variação entre programas de validação.

**"Qual é a hipótese?"**
Estudo **descritivo** não exige hipótese direcional — exigiria se fosse confirmatório. O que há são **expectativas declaradas**: que a prevalência se concentra em poucas classes, que A6 (extensão) é específica de programa e portanto não comparável entre jurisdições, e que a causa-raiz não é observável automaticamente. **Declarar isso como expectativa, não como hipótese a testar, é a postura correta** — e uma hipótese direcional pode emergir do piloto, para o estudo principal.

**"Como você sabe que o Arelle está certo?"**
Não se assume: é um processador **certificado pela XBRL International como Validating Processor**, e é o mesmo motor usado em programas de reporte reais. Além disso, o estudo **não avalia o Arelle** — usa-o como instrumento, e o que se reporta é **concordância entre duas jurisdições medidas pelo mesmo instrumento**. Se o Arelle errar, ele erra de forma pareada — o que **não** elimina o erro, e por isso a limitação entra na seção de ameaças.

**"Qual a contribuição se tudo der certo?"**
(i) Uma **taxonomia com confiabilidade medida** (κ) — não uma lista inventada; (ii) um **perfil de prevalência** em instâncias publicadas; (iii) um **pipeline reprodutível**; (iv) uma **delimitação clara do que não é observável** a partir da saída de um validador — que é uma contribuição metodológica tanto quanto empírica.

**"O que acontece se o κ vier baixo?"**
O estudo muda de produto: o achado passa a ser que **a categorização de defeitos XBRL não é estável entre codificadores**, o que é relevante por si — significa que as taxonomias publicadas na literatura podem não ser reproduzíveis. É resultado, não fracasso. E o critério de decisão já está declarado **antes** de ver os dados, o que evita ajuste post-hoc.

---

### 2.5 Roteiro dos 10 minutos

**Não leia a proposta. Apresente as decisões e o que pode dar errado.**

| Tempo | Slide | Conteúdo | Mensagem |
|---|---|---|---|
| 0:00–0:45 | 1 | Título, aluno, disciplina | — |
| 0:45–2:00 | 2 | **Objeto:** o artefato e o enquadramento (instância = código sob contrato) | "É ES, não contabilidade" |
| 2:00–3:00 | 3 | **Finalidade:** primazia de caracterizar + por quê | "Caracterizar antes de avaliar" |
| 3:00–3:45 | 4 | **Ambiente:** Arelle como instrumento certificado; só dados públicos | "Não dependo de acesso institucional" |
| 3:45–5:00 | 5 | **Foco:** VD × FI; as **duas dimensões** da taxonomia (A e B) | "Causa-raiz não é observável automaticamente" |
| 5:00–6:00 | 6 | **Como valido:** determinismo → κ → triangulação → reprodutibilidade | "A taxonomia tem que provar que é confiável" |
| 6:00–8:00 | 7 | **Piloto:** as 6 fases com critérios de decisão | "O piloto existe para derrubar premissas" |
| 8:00–9:15 | 8 | **Ameaças:** R1 (jurisdição ≠ qualidade), R2 (só instâncias aceitas), R4 (escopo) | **Mostrar que sei onde o desenho quebra** |
| 9:15–10:00 | 9 | **Corte de escopo:** dentro × trabalho futuro | "Uma pergunta bem respondida" |

**Se o tempo apertar, corte os slides 3 e 4 — nunca o 8.** A seção de ameaças é o que distingue uma meta experimental de uma lista de intenções, e é o que este professor avalia.

**Frase de fechamento sugerida:**
> *"O piloto está desenhado para que um resultado negativo seja informativo. Se a taxonomia não sobreviver ao teste de concordância, isso é o achado — e é melhor descobrir agora."*

---

## 3. Checklist de conferência com o pedido do professor

| Item pedido em `av1.pdf` | Onde está | Status |
|---|---|---|
| Meu artigo / tema | Cabeçalho + §1.1 | ✅ |
| Estabelecer a meta experimental | §1.2, §1.7 | ✅ |
| Objeto de análise (processo/produto/modelo) | §1.1 — **produto (artefato)** | ✅ |
| Finalidade (caracterizar / avaliar) | §1.2 — **primazia: caracterizar** | ✅ |
| Foco (variáveis de interesse) | §1.3 — VD × FI, taxonomia A/B | ✅ |
| Perspectiva (ponto de vista) | §1.4 | ✅ |
| Ambiente (contexto) | §1.5 | ✅ |
| Como poderei validar | §1.6 — 6 frentes | ✅ |
| Primeiro estudo piloto (a proposta) | §1.7 — 6 fases + critérios | ✅ |
| Se dupla/trio, mesmo PDF | — | ⚠️ **[DECIDIR]** trabalho individual ou em grupo? |
| Nome e orientadora | cabeçalho | ⚠️ **[DECIDIR]** preencher |

---

## 4. O que falta você decidir

1. **[DECIDIR] Individual ou em grupo?** O aviso diz que dupla/trio enviam o mesmo PDF. Isso muda a divisão de trabalho — em especial, quem é o **segundo codificador** (§1.6, frente 2). Se houver colegas, o κ fica barato.
2. **[DECIDIR] Nome da orientadora** (campo em branco no cabeçalho).
3. **[DECIDIR] Ano/trimestre da amostra da SEC** — sugiro o trimestre mais recente com pacote fechado, por volume e maturidade da taxonomia.
4. **[VERIFICAR] A janela de mudança de versão de taxonomia** dentro do período amostrado — se existir, habilita o componente quase-experimental antes/depois (§2.1, R5).
5. **[DECIDIR] Dimensão B entra ou não no piloto?** Recomendação: **não** — só Dimensão A. B fica para a subamostra anotada, ou para a dissertação.
6. **[DECIDIR] Nível de rigor do EFM:** `efm-blocking` (pragmático) como linha de base, com `efm-strict` como sensibilidade — ou apenas um deles? **Recomendação: reportar os dois.** É barato (mesma instância, duas execuções) e antecipa o risco R1.

---

**Referências de apoio desta proposta**

- Arelle — plataforma XBRL de código aberto, certificada como Validating Processor. Documentação: <https://arelle.readthedocs.io/en/latest/>
- Arelle — operação por linha de comando: <https://arelle.readthedocs.io/en/latest/command_line.html>
- Arelle — plugins de validação (EFM, ESEF, HMRC): <https://arelle.readthedocs.io/en/latest/plugins/popular/validation.html>
- Arelle — ESEF (European Single Electronic Format): <https://arelle.readthedocs.io/en/latest/esef.html>
- SEC — *Financial Statement and Notes Data Sets*: <https://www.sec.gov/data/financial-statements/aqfs.pdf>
- SEC — catálogo de dados abertos: <https://catalog.data.gov/dataset/financial-statement-and-notes-data-sets>
- FDIC e uso de XBRL em reporte bancário: <https://xbrl.us/home/priorities/filers/fdic-reporting/>
- Wohlin, C. et al. *Experimentation in Software Engineering* — taxonomia de desenhos (observacional × experimental) e ameaças à validade.
- Juristo, N.; Moreno, A. *Basics of Software Engineering Experimentation* — definição de experimento, caracterização × avaliação.
- Estudo de qualidade de relatórios ESEF (exemplo de taxonomia de defeitos aplicada): <https://2021.eurofiling.info/wp-content/uploads/2021/12/ESEF-2020-iXBRL-Filing-Study-Research-by-Shraddha-Bagul.pdf>
