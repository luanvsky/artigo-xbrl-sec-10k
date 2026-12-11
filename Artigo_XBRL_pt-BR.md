# Caracterização Empírica de Defeitos de Validação XBRL em Formulários 10-K da SEC (U.S. Securities and Exchange Commission)

## Autores

- Victor Cesar Santos de Melo
- Prof. Dr. Fabio Gomes Rocha
- Prof. Dr. Methanias Colaco Junior

## Resumo

Formulários XBRL são artefatos legíveis por máquina validados por motores de
regras antes da publicação, mas os defeitos de validação residuais que
sobrevivem a essas verificações não foram caracterizados quantitativamente. Este
estudo mede quais classes de achados de validação permanecem em formulários 10-K
da SEC e como se distribuem entre os formulários. Validamos 100 formulários 10-K
sorteados aleatoriamente do primeiro trimestre de 2026 com o Arelle 2.45.3 sob o
disclosure system `efm-blocking` da SEC, em conjunto com os plugins EFM, SEC
Inline Transforms e Xule/DQCRT, executando cada formulário duas vezes para testar
determinismo. Dois codificadores classificaram independentemente os 30 tipos de
mensagem produzidos pelo validador em uma taxonomia de onze classes
(kappa = 0,918; IC 95% 0,789–1,000) e as divergências foram adjudicadas. As 200
execuções ativaram os três plugins em todos os casos, e 99 dos 100 pares de
formulários produziram logs equivalentes após normalização. A primeira execução
gerou 4.547 entradas de aviso/erro, que se expandiram em 10.764 ocorrências
referenciadas; 96 formulários continham ao menos uma. Achados estruturais/esquema
lideram a contagem de ocorrências (31,40%), seguidos por dimensionais (30,04%),
de conceito/versão de taxonomia (24,60%) e de exposição Inline XBRL (13,72%). No
nível do formulário a ordem se inverte: exposição Inline XBRL afeta 86,46% dos
formulários e conceito/versão de taxonomia 78,12%, enquanto achados estruturais
alcançam apenas 9,38%. Quatro códigos concentrados em três formulários respondem
por 60,0% de todas as ocorrências, de modo que contagens por ocorrência descrevem
poucos emissores ruidosos e não a população. Contribuímos com um pipeline
reprodutível de medição, um procedimento auditável de classificação de códigos e
evidência de que frequência por ocorrência e prevalência por formulário respondem
a perguntas diferentes sobre defeitos de validação XBRL.

**Palavras-chave:** XBRL, SEC, EFM, Arelle, engenharia de software empírica,
defeitos de validação

## 1. Introdução

As demonstrações financeiras protocoladas na U.S. Securities and Exchange
Commission (SEC) deixaram de ser documentos simples. Desde a obrigatoriedade do
Inline XBRL, cada formulário 10-K carrega uma instância legível por máquina que
precisa satisfazer um conjunto de verificações automatizadas em camadas antes de
ser aceito: as regras de validação do EDGAR Filing Manual (EFM), as
transformações Inline XBRL da SEC e as regras de qualidade de dados mantidas pelo
Data Quality Committee (DQC) e executadas por meio do Xule. Os emissores operam,
portanto, sob escrutínio automatizado contínuo, e a saída do validador é ela
mesma um artefato que pode ser observado, contado e classificado.

A literatura sobre adoção de XBRL tem se concentrado em por que as organizações
adotam ou resistem ao padrão, e não no que permanece defeituoso após a adoção.
Skrypnyk e Ivanovych (2026) sintetizam a experiência do setor público e organizam
os obstáculos em quatro dimensões: técnica, organizacional, institucional e de
recursos. Entre os obstáculos técnicos, listam a complexidade da taxonomia, a
integração com sistemas legados de gestão financeira e a qualidade dos dados.
Afirmam explicitamente que "garantir acurácia, completude e consistência dos
dados tagueados exige protocolos robustos de validação e processos de garantia de
qualidade", e identificam a validação como desafio contínuo, não como problema
resolvido. A afirmação é plausível e amplamente repetida, mas o estudo é
qualitativo: apoia-se em uma revisão de 28 fontes e em análise comparativa de
casos documentados, e não mede com que frequência achados de validação de fato
sobrevivem nos formulários publicados, nem quais tipos predominam.

Essa lacuna de medição importa para a pesquisa e para a prática. Para a pesquisa,
caracterizar os achados de validação residuais é pré-requisito para estudar suas
causas: sem saber quais classes existem e como se distribuem, é impossível
relacioná-las a características do emissor, ao ferramental ou à complexidade do
reporte. Para a prática, emissores e reguladores precisam saber se a camada de
validação é quase determinística e se poucas regras ou poucos emissores geram a
maior parte da saída, porque essas duas respostas implicam estratégias de
correção muito diferentes.

Este estudo aborda a lacuna com uma caracterização empírica de formulários 10-K da
SEC. Validamos uma amostra aleatória de 100 formulários do primeiro trimestre de
2026 com o Arelle sob o disclosure system `efm-blocking`, executamos cada
formulário duas vezes para testar determinismo, extraímos e deduplicamos as
ocorrências referenciadas e as classificamos em uma taxonomia de onze classes cuja
confiabilidade é estimada com dois codificadores independentes. Quatro perguntas
orientam o trabalho:

- **PQ1:** Quais classes de defeito de validação são observadas em instâncias
  10-K da SEC?
- **PQ2:** Qual a prevalência absoluta e relativa de cada classe?
- **PQ3:** A classificação alcança concordância substancial entre dois
  codificadores?
- **PQ4:** O Arelle produz resultados determinísticos para a mesma instância e
  configuração?

As contribuições são: (i) um pipeline reprodutível que separa entradas de log de
ocorrências referenciadas e registra hashes de cada pacote; (ii) um procedimento
auditável de classificação com guia neutro, planilhas cegas, kappa de Cohen e
adjudicação documentada; e (iii) evidência de que a frequência por ocorrência e a
prevalência por formulário ordenam as classes de defeito de forma quase inversa,
porque poucos formulários emitem milhares de achados. Este último ponto implica
que estudos que reportam apenas uma das duas medidas podem chegar a conclusões
opostas sobre qual classe de defeito predomina.

## 2. Trabalhos Relacionados

### 2.1 XBRL como tecnologia de reporte

O XBRL marca elementos de dados individuais em relatórios financeiros para que
programas possam extraí-los, validá-los e compará-los sem redigitação manual
(Debreceny et al., 2005). Evidência inicial associou o padrão à redução do tempo
de coleta e a menos erros de transcrição (Bovee et al., 2002), e trabalhos
posteriores examinaram se as taxonomias nacionais se ajustavam à prática de
reporte existente (Valentinetti & Rea, 2011). Esses estudos estabelecem a
justificativa para a adoção e o problema de aderência; não examinam os achados
residuais que sobrevivem à validação.

### 2.2 Barreiras de adoção no setor público

O estudo base deste trabalho (Skrypnyk & Ivanovych, 2026) revisa a literatura do
setor público e agrupa as barreiras em quatro dimensões. As barreiras técnicas
incluem complexidade da taxonomia, integração com sistemas legados de informação
de gestão financeira e garantia de qualidade dos dados. As barreiras
organizacionais incluem resistência à mudança, compreensão limitada da tecnologia
e alocação insuficiente de recursos (Henderson et al., 2012). As barreiras
institucionais incluem governança fragmentada, ausência de mandatos e engajamento
fraco com organismos normatizadores (Cordery et al., 2019). Os autores também
relatam que a adoção significativa exige de três a cinco anos e liderança
sustentada.

Duas características desse estudo definem a lacuna que este artigo preenche.
Primeiro, sua evidência é documental: uma revisão de 28 fontes mais análise
comparativa de casos do governo federal dos Estados Unidos, de Estados-membros da
União Europeia e de governos estaduais australianos. Segundo, a validação aparece
como dificuldade *alegada*, e não como fenômeno medido. A mesma limitação surge na
literatura de adoção de forma mais ampla: a não adoção e os determinantes da
adoção são estudados (Doolin & Troshani, 2007; Dunne et al., 2013), mas a
qualidade dos artefatos produzidos por quem adota não é caracterizada
quantitativamente.

### 2.3 Validação XBRL e regras de qualidade

No lado regulatório, a SEC opera a validação EFM, as verificações de transformação
Inline XBRL e as regras DQC. São artefatos de engenharia com implementações
publicadas, e ferramentas de código aberto como o Arelle as executam. As regras
são numerosas e mudam a cada versão da taxonomia, o que torna o próprio validador
objeto de estudo: seu determinismo, a construção de suas mensagens e a forma como
expande uma única mensagem agrupada em muitas referências de fato afetam qualquer
medição construída sobre sua saída. Não temos conhecimento de trabalho anterior
que reporte a reprodutibilidade dessa pilha específica de validação em uma amostra
aleatória de formulários, nem que separe entradas de log de ocorrências
referenciadas ao contar achados.

### 2.4 Trabalhos de taxonomia e confiabilidade em engenharia de software empírica

A engenharia de software empírica trata instrumentos de classificação como
dispositivos de medição que exigem validação antes do uso. Duas práticas são
padrão e são adotadas aqui: o instrumento é calibrado em um piloto antes de ser
aplicado em escala, e sua confiabilidade é estimada com um coeficiente de
concordância, e não declarada como evidente. O kappa de Cohen é a escolha usual
para dois codificadores e categorias nominais; este estudo adota 0,61 como limiar
de concordância substancial, fixado previamente no protocolo experimental. Uma
segunda salvaguarda, menos frequentemente reportada, é a verificação de que os
codificadores não reutilizaram as respostas um do outro; operacionalizamos isso
como a proporção de textos de justificativa idênticos entre as planilhas.

Uma terceira preocupação é a unidade de análise. Quando uma regra pode disparar
centenas de vezes em um único artefato, codificar cada disparo como observação
independente infla a amostra aparente e pode produzir concordância muito alta que
reflete a regra, e não o codificador. Estimamos, portanto, a confiabilidade no
nível do tipo de mensagem e aplicamos as categorias resultantes às ocorrências,
que é o desenho mais coerente com o fato de a taxonomia ser determinada pela
regra.

### 2.5 Posicionamento

O Quadro 2.1 resume a diferença entre o estudo base e este.

**Quadro 2.1.** Comparação entre o estudo base e este estudo.

| Aspecto | Skrypnyk & Ivanovych (2026) | Este estudo |
|---|---|---|
| Objeto | Adoção de XBRL por entidades do setor público | Achados de validação em formulários 10-K publicados pela SEC |
| Evidência | 28 fontes; análise comparativa de casos | 100 formulários sorteados; 200 execuções de validação |
| Método | Síntese qualitativa e análise temática | Caracterização quantitativa com estimação de confiabilidade |
| Validação | Discutida como barreira de implementação | Medida, classificada e contada |
| Unidade | Categoria de barreira | Ocorrência de validação referenciada |
| Confiabilidade | Não aplicável | Kappa de Cohen com dois codificadores independentes |

Os dois estudos são complementares, e não concorrentes: o estudo base explica por
que as organizações têm dificuldade de adotar o padrão, e este mede o que os
artefatos resultantes contêm depois que a adoção ocorreu.

## 3. Método de Pesquisa

Este estudo segue o roteiro de experimento definido por Colaço Junior e Colaco
(2026), estruturando as atividades a partir da **Definição do Objetivo** em
diante. O desenho experimental adota a estrutura Goal–Question–Metric (GQM) e
incorpora as práticas de validação de instrumento recomendadas pela engenharia de
software empírica (Basili et al., 1996; Colaço Júnior, 2025, cap. 8).

### 3.1 Definição do Objetivo

Esta atividade corresponde ao primeiro passo do roteiro de experimento de Colaço Junior e Colaco (2026), que estabelece o objetivo do estudo antes de qualquer decisão de desenho, amostragem ou instrumentação. O objetivo foi formulado usando a estrutura Goal–Question–Metric (GQM), recomendada para experimentos de engenharia de software empírica (Basili et al., 1996; Colaço Júnior, 2025, cap. 8):

- **Analisar** instâncias XBRL publicadas pela SEC
- **Com o propósito de** caracterização
- **Com relação a** classe e frequência de defeitos
- **Da perspectiva de** pesquisadores de engenharia de software empírica
- **No contexto de** formulários 10-K

O objetivo é intencionalmente descritivo e não explicativo: o estudo não busca identificar causas dos defeitos, mas sim caracterizar quais classes de defeito de validação sobrevivem nos formulários 10-K publicados, com que frequência aparecem e se a medição é confiável. Essa delimitação é deliberada porque o objeto de estudo é a saída do validador, e não o processo de elaboração dos formulários pelas entidades reportantes. Consequentemente, as decisões de desenho posteriores --- amostragem, configuração do validador, unidade de análise e procedimento de classificação --- foram todas tomadas para servir a esse objetivo de caracterização, e não para testar relações causais entre características do emissor e defeitos de validação.

A escolha dos formulários 10-K como contexto se justifica por três razões. Primeiro, o 10-K é o relatório anual mais abrangente exigido pela SEC, contendo demonstrações financeiras completas e notas explicativas, o que o torna o formulário mais propenso a conter instâncias XBRL complexas e, portanto, defeitos de validação. Segundo, os formulários 10-K são submetidos em massa pelo sistema EDGAR da SEC, fornecendo uma população bem definida e acessível para amostragem aleatória. Terceiro, a validação XBRL da SEC (EFM, SEC Inline Transforms e DQC) é aplicada a esses formulários no momento da submissão, de modo que os achados de validação refletem o estado real dos artefatos publicados, e não simulações ou ambientes de teste.

O objetivo também define o escopo de validade do estudo: as conclusões se aplicam a formulários 10-K da SEC validados com a pilha de validação configurada (Arelle 2.45.3, disclosure system `efm-blocking`, regras EFM v78, SEC Inline Transforms 19.2 e Xule/DQCRT 3.0.30057) e não se estendem automaticamente a outros tipos de formulário (por exemplo, 10-Q, 8-K) nem a outras configurações de validação.

### 3.2 Planejamento

#### 3.2.1 Perguntas de pesquisa e hipóteses

Quatro perguntas de pesquisa e quatro hipóteses foram fixadas previamente no
protocolo experimental.

**Quadro 3.1.** Perguntas de pesquisa e hipóteses.

| ID | Pergunta ou hipótese |
|---|---|
| PQ1 | Quais classes de defeito de validação são observadas em instâncias 10-K da SEC? |
| PQ2 | Qual a prevalência absoluta e relativa de cada classe? |
| PQ3 | A classificação alcança concordância substancial entre dois codificadores? |
| PQ4 | O Arelle produz resultados determinísticos para a mesma instância e configuração? |
| H1 | Estrutural/Esquema (`ESTRUTURA_SCHEMA`) é a classe mais prevalente. |
| H2 | A soma de Estrutural/Esquema (`ESTRUTURA_SCHEMA`) e Tipo/Formato (`TIPO_FORMATO`) supera a soma das demais classes. |
| H3 | A concordância entre dois codificadores alcança kappa de Cohen $\ge$ 0,61. |
| H4 | Duas execuções consecutivas da mesma instância produzem saída equivalente após normalização. |

H1 e H2 são caracterizações exploratórias e são avaliadas pela ordenação das
estimativas e de seus intervalos, e não por teste de significância. H3 e H4 são
critérios de validação do instrumento: se falharem, a medição em si não é
confiável.

A ordem das hipóteses reflete a lógica do roteiro de experimento: antes de
interpretar qualquer achado, é preciso garantir que o instrumento de medição seja
válido e confiável. H3 estabelece que a classificação de defeitos entre dois
codificadores independentes deve alcançar concordância substancial (kappa de
Cohen $\ge$ 0,61, conforme Landis e Koch, 1977), o que garante que a unidade de
análise --- a ocorrência de validação referenciada --- seja identificada de forma
consistente. H4 estabelece que o validador (Arelle) produz saída determinística
para a mesma instância e configuração, o que garante que as medições são
reproduzíveis e não artefatos de variação aleatória da ferramenta. Somente se H3
e H4 forem suportados, H1 e H2 podem ser interpretados como caracterizações
válidas da população de formulários 10-K da SEC.

Cada hipótese está vinculada a uma ou mais perguntas de pesquisa: H1 e H2
respondem a PQ1 e PQ2 (quais classes de defeito são observadas e qual sua
prevalência), enquanto H3 responde a PQ3 (concordância entre codificadores) e H4
responde a PQ4 (determinismo do validador). Essa vinculação explícita garante
que cada pergunta de pesquisa tenha uma hipótese correspondente e que cada
hipótese seja testável com os dados coletados no protocolo experimental.

#### 3.2.2 Amostra

A amostragem segue o roteiro de experimento de Colaço Junior e Colaco (2026), que
exige definição explícita da população, do quadro amostral, do tamanho da amostra
e do procedimento de seleção antes da coleta de dados.

- **Fonte e formulário:** SEC Financial Statement Data Set, submissões 10-K.
- **População:** todos os formulários 10-K publicados pela SEC no primeiro
  trimestre de 2026.
- **Quadro amostral:** 4.262 formulários 10-K elegíveis do primeiro trimestre de
  2026 da SEC.
- **Piloto instrumental concluído:** SEC 2026 Q2; 570 registros elegíveis no
  quadro amostral do piloto; 10 submissões sorteadas com seed `20261220`.
- **Entrada do piloto:** pacote ZIP XBRL completo de cada submissão; SHA-256
  registrado em `piloto_SEC/manifest.json`.
- **Amostra principal:** 100 formulários do primeiro trimestre de 2026 da SEC,
  sorteados aleatoriamente entre os 4.262 formulários elegíveis com seed
  `20261220`.
- **Tamanho da amostra:** 100 formulários, com duas execuções de validação por
  formulário (200 execuções totais), permitindo avaliar tanto a prevalência de
  defeitos quanto o determinismo do validador.
- **Situação da amostra principal:** coletada e validada. Os 100 pacotes XBRL e
  os 200 logs estão registrados em `amostra_principal_SEC/manifest.json`, com o
  SHA-256 de cada pacote.
- **Exclusões:** nenhuma substituição foi necessária; nenhum formulário sorteado
  foi descartado. A ausência de exclusões é ela mesma resultado do protocolo de
  download identificado, que repete falhas transitórias em vez de descartar
  formulários.

O tamanho da amostra de 100 formulários foi definido no protocolo experimental
como um equilíbrio entre precisão da estimativa de prevalência e viabilidade da
codificação manual de cada ocorrência de validação. Com 100 formulários e
aproximadamente 100 ocorrências de validação por formulário, a amostra produz
cerca de 10.000 ocorrências, suficiente para estimar a prevalência relativa de
cada classe de defeito com intervalos de confiança estreitos e para avaliar a
concordância entre codificadores com potência adequada.

O uso de uma seed fixa (`20261220`) tanto para o piloto quanto para a amostra
principal garante reprodutibilidade da seleção: qualquer pesquisador que repita
o procedimento com a mesma seed obtém o mesmo conjunto de formulários. Os
SHA-256 de cada pacote XBRL são registrados para permitir verificação da
integridade dos dados e replicação exata do estudo.

#### 3.2.3 Instrumento

**Quadro 3.2.** Configuração do instrumento de validação.

| Componente | Versão |
|---|---|
| Arelle | 2.45.3 (64 bits) |
| Python | 3.12.10 |
| Sistema operacional | Windows 64 bits |
| Disclosure system | `efm-blocking` |
| Regras SEC EFM | v78 (release 26.3) |
| Plugin EFM | 1.26.3 |
| SEC Inline Transforms | 19.2 |
| Xule / DQCRT | 3.0.30057 |

O instrumento de validação é a pilha de software da SEC para validação de
instâncias XBRL, executada através do Arelle, o validador de código aberto
mantido pela própria SEC. Cada componente da pilha tem um papel específico na
detecção de defeitos:

- **Arelle 2.45.3 (64 bits):** validador XBRL de linha de comando da SEC,
  responsável por carregar a instância, aplicar as regras de validação e emitir
  os logs de ocorrência.
- **Python 3.12.10:** ambiente de execução do Arelle e dos scripts de automação
  do experimento (download, extração, execução do validador e normalização de
  logs).
- **Windows 64 bits:** sistema operacional utilizado em todas as execuções,
  garantindo consistência de ambiente entre piloto e amostra principal.
- **Disclosure system `efm-blocking`:** sistema de divulgação da SEC que ativa o
  conjunto completo de regras de validação EFM, incluindo regras de bloqueio que
  impedem a submissão de instâncias com defeitos críticos.
- **Regras SEC EFM v78 (release 26.3):** conjunto de regras de validação da SEC
  (EFM --- EDGAR Filer Manual) que verificam conformidade da instância XBRL com
  o esquema, a taxonomia e as regras de negócio da SEC.
- **Plugin EFM 1.26.3:** plugin do Arelle que implementa as regras EFM da SEC.
- **SEC Inline Transforms 19.2:** transformações para instâncias XBRL em linha
  (Inline XBRL, iXBRL), o formato utilizado nos formulários 10-K da SEC.
- **Xule / DQCRT 3.0.30057:** motor de regras Xule e Data Quality Check Rules
  Toolkit, responsável por regras de qualidade de dados adicionais além das
  regras EFM tradicionais.

A configuração foi mantida idêntica entre o piloto e a amostra principal para
garantir comparabilidade dos resultados. Qualquer mudança na pilha de validação
entre as duas fases poderia introduzir variação nos defeitos detectados que não
seria atribuível às instâncias XBRL em si, mas sim à configuração do instrumento.

A saída da validação é um log XML. A ativação dos plugins é confirmada **pelo
próprio log**, e não pelo código de retorno do processo, porque um código de
retorno zero não estabelece que as verificações EFM, de transformação e DQC
realmente executaram. Commits dos plugins, hashes dos pacotes, logs e as duas
repetições de cada formulário são registrados no manifesto, de modo que a
configuração exata pode ser reconstruída.

#### 3.2.4 Piloto Instrumental

O piloto instrumental segue a atividade de piloto prevista no roteiro de
experimento de Colaço Junior e Colaco (2026), que exige validação do protocolo
de coleta, do instrumento e dos procedimentos de análise antes da execução do
estudo principal. O piloto foi executado com 10 submissões sorteadas do quadro
amostral de 570 registros elegíveis do SEC 2026 Q2, com seed `20261220`. Cada
submissão foi baixada como pacote ZIP XBRL completo, com SHA-256 registrado em
`piloto_SEC/manifest.json`.

O piloto serviu para validar quatro aspectos do protocolo experimental:

1. **Protocolo de download:** confirmou que a repetição de falhas transitórias é
   suficiente para baixar todos os formulários sorteados sem necessidade de
   exclusões ou substituições.
2. **Configuração do Arelle:** confirmou que a pilha de validação (Arelle 2.45.3,
   disclosure system `efm-blocking`, regras EFM v78, SEC Inline Transforms 19.2,
   Xule/DQCRT 3.0.30057) executa sem erros de configuração em instâncias 10-K
   reais.
3. **Extração de ocorrências de validação:** confirmou que os logs de validação
   podem ser extraídos e normalizados de forma consistente entre execuções.
4. **Codebook de classificação:** revelou a necessidade de distinguir
   subcategorias dentro da classe Estrutural/Esquema, dada a alta concentração
   de ocorrências em poucos códigos de log.

O piloto gerou 20 execuções de validação (duas por submissão) e 198 ocorrências
de validação, distribuídas em 5 códigos de log:

- `EFM.5.02.05.14.hidden-fact-eligible-for-transform`: 184 ocorrências
- `EFM.5.02.05.14.hidden-fact-not-referenced`: 6 ocorrências
- `EFM.6.05.42`: 6 ocorrências
- `DQC.US.0015.907`: 1 ocorrência
- `xmlSchema:valueError`: 1 ocorrência

A alta concentração em um único código de log (184 de 198 ocorrências, ou 93%)
indicou que o codebook de classificação precisava distinguir subcategorias
dentro da classe Estrutural/Esquema. Esse achado do piloto diretamente influenciou
a estrutura do codebook final, que separa defeitos estruturais de defeitos de
esquema e de tipo/formato.

O piloto também confirmou que o procedimento de duas execuções por submissão é
viável e que o determinismo do validador pode ser avaliado comparando a saída
das duas execuções após normalização. Nenhum ajuste no protocolo foi necessário
após o piloto, e a amostra principal foi coletada seguindo o mesmo procedimento
validado.

O piloto utilizou um conjunto independente de 10 submissões do segundo trimestre
de 2026 (570 registros elegíveis), e não uma subamostra da amostra principal do
primeiro trimestre de 2026 (4.262 elegíveis). Por ser instrumental — calibrar o
protocolo e o codebook antes do estudo principal, com a mesma configuração de
validação e a mesma seed —, a diferença de trimestre não afeta as estimativas da
amostra principal, e os resultados do piloto não foram agregados aos do estudo
principal.

Detalhes adicionais do piloto estão em `Relatorio_Piloto_SEC_2026Q2.md`,
`Codebook_Classificacao_XBRL_v0.1.md` e `piloto_SEC/manifest.json`.

### 3.3 Operação

A execução do experimento compreendeu a validação dupla de cada formulário da
amostra principal com o Arelle 2.45.3 configurado conforme o Quadro 3.2. Cada
formulário foi processado duas vezes consecutivamente, gerando 200 execuções no
total. A ativação dos três plugins (EFM, SEC Inline Transforms, Xule/DQCRT) foi
confirmada pelo próprio log de validação em todas as execuções. Os pacotes XBRL
originais, os logs brutos e os manifestos com hashes SHA-256 foram preservados
para reprodutibilidade.

O procedimento de operação segue o roteiro de experimento de Colaço Junior e
Colaco (2026), que define a operação como a fase de execução do desenho
experimental, incluindo coleta de dados, execução do instrumento e registro de
evidências. Para cada um dos 100 formulários sorteados:

1. O pacote ZIP XBRL foi baixado do sistema EDGAR da SEC, com repetição
   automática de falhas transitórias até o download bem-sucedido.
2. O SHA-256 do pacote foi calculado e registrado no manifesto da amostra
   principal (`amostra_principal_SEC/manifest.json`).
3. O pacote foi extraído e a instância XBRL principal foi identificada.
4. O Arelle 2.45.3 foi executado com a configuração do Quadro 3.2, gerando um
   log XML de validação.
5. A ativação dos plugins EFM, SEC Inline Transforms e Xule/DQCRT foi verificada
   pelo conteúdo do log de validação.
6. O formulário foi processado uma segunda vez, repetindo os passos 3 a 5, para
   gerar o par de execuções necessário para avaliar o determinismo (H4).
7. Ambos os logs XML brutos foram preservados, juntamente com o pacote XBRL
   original e o hash SHA-256.

A execução dupla de cada formulário serve a dois propósitos: (1) permitir a
avaliação do determinismo do validador (H4), comparando a saída das duas
execuções após normalização; e (2) fornecer duas execuções independentes que
podem ser usadas para estimar a reprodutibilidade da medição. A normalização
remove campos operacionais (como timestamps e caminhos de arquivo) que variam
entre execuções mas não afetam o conteúdo dos defeitos de validação.

Todas as 200 execuções foram concluídas sem falhas de execução do validador.
Nenhum formulário da amostra principal precisou ser substituído ou excluído,
consistente com o resultado do piloto.

### 3.4 Análise e Interpretação

A fase de análise segue o roteiro de experimento de Colaço Junior e Colaco
(2026), que define a análise como a fase de processamento dos dados coletados,
estimativa de métricas e teste de hipóteses. A análise foi conduzida em sete
etapas:

1. **Extração e normalização de ocorrências:** cada log XML de validação foi
   processado para extrair entradas de aviso e erro. Entradas agrupadas foram
   expandidas em referências individuais, e alertas duplicados para a mesma chave
   foram deduplicados. A normalização removeu campos operacionais (timestamps,
   caminhos de arquivo) que variam entre execuções mas não afetam o conteúdo dos
   defeitos.
2. **Definição da unidade de análise:** uma ocorrência de fato ou de referência
   de esquema no log, deduplicada por accession, código de mensagem, conceito da
   regra, QName do fato, arquivo, linha, fragmento, contexto e unidade. Mensagens
   agrupadas são expandidas por referência; um alerta duplicado para a mesma
   chave conta uma vez.
3. **Classificação por classe de defeito:** cada ocorrência foi classificada em uma
   das onze classes do codebook — `ESTRUTURA_SCHEMA`, `DIMENSIONAL`,
   `TAXONOMIA_CONCEITO`, `IXBRL_EXIBICAO`, `CALCULO`, `REGRA_SEMANTICA`,
   `CONSISTENCIA`, `TIPO_FORMATO`, `FORMULA`, `EXTENSAO` e `NAO_CLASSIFICAVEL` —
   usando o Guia do Codificador (`Guia_Codificador_XBRL_v0.1.md`) e o Codebook de
   Classificação (`Codebook_Classificacao_XBRL_v0.1.md`). Três classes (`FORMULA`,
   `EXTENSAO`, `NAO_CLASSIFICAVEL`) não tiveram ocorrências na amostra principal
   (Quadro 4.4).
4. **Estimativa de frequências:** frequência absoluta e relativa por classe,
   usando ocorrências como denominador. Também foi estimada a prevalência por
   formulário (formulários com ao menos uma ocorrência da classe), usando como
   denominador os formulários que produziram alguma ocorrência.
5. **Estimativa de intervalos de confiança:** bootstrap agrupado com reamostragem
   de formulários para as proporções, porque os códigos se concentram em poucos
   formulários; intervalo de Wilson para a prevalência por formulário.
6. **Avaliação de confiabilidade:** kappa de Cohen com intervalo bootstrap de
   95%, calculado apenas após duas classificações independentes e no nível do
   tipo de mensagem. Uma verificação de independência avaliou a proporção de
   textos de justificativa idênticos entre as duas planilhas de codificação; uma
   razão igual ou superior a 0,9 invalida a estimativa de concordância, pois
   indicaria que os codificadores não trabalharam de forma independente.
7. **Teste de hipóteses:** H1 e H2 são avaliadas pela ordenação das estimativas e
   de seus intervalos, e não por teste de significância, por serem caracterizações
   exploratórias. H3 e H4 são critérios binários de validação do instrumento: H3
   exige kappa de Cohen $\ge$ 0,61 (concordância substancial, Landis e Koch, 1977) e
   H4 exige que duas execuções consecutivas da mesma instância produzam saída
   equivalente após normalização.

Uma análise de sensibilidade com o perfil `efm` em subamostra foi planejada, mas
não foi executada e é declarada como limitação (Seção 6).

### 3.5 Embalagem e Comunicação

A embalagem e comunicação seguem a última atividade do roteiro de experimento de
Colaço Junior e Colaco (2026), que exige que todos os artefatos do experimento
sejam organizados, documentados e disponibilizados para permitir auditoria
completa e replicação independente.

Os resultados são apresentados em tabelas com intervalos de confiança, figuras
resumindo a distribuição de classes e texto narrativo que conecta as evidências
às perguntas de pesquisa e hipóteses. Todos os artefatos computacionais
(pipelines, manifestos, planilhas de codificação, guia do codificador) são
disponibilizados conforme a Seção 7, permitindo auditoria completa e replicação
independente.

Os artefatos embalados incluem:

- **Pipeline de execução:** `Executar_Piloto_SEC.py` (seleção, download,
  validação dupla, extração, deduplicação) e `Analisar_Codificacoes_XBRL.py`
  (kappa, frequências por classe, intervalos), ambos cobertos por testes
  automatizados.
- **Proveniência:** manifestos `amostra_principal_SEC/manifest.json` e
  `piloto_SEC/manifest.json` com SHA-256 de cada pacote XBRL, URL de origem,
  logs de validação, versão do Arelle, versão do Python e commits dos plugins.
- **Instrumento de classificação:** guia de codificação
  (`Guia_Codificador_XBRL_v0.1.md`), duas planilhas cegas e planilha adjudicada,
  permitindo auditoria linha a linha da análise de confiabilidade.
- **Documentação do protocolo:** protocolo experimental
  (`Protocolo_XBRL_v0.1.md`), meta-experimental (`Meta_Experimental_XBRL.md`),
  relatório do piloto (`Relatorio_Piloto_SEC_2026Q2.md`) e codebook
  (`Codebook_Classificacao_XBRL_v0.1.md`).
- **Fonte de dados:** formulários públicos do EDGAR da SEC; redistribuímos apenas
  saídas derivadas (logs, contagens, planilhas), não os pacotes originais.
- **Licenciamento:** formulários da SEC são de domínio público; Arelle e plugins
  mantêm suas licenças, citadas por commit.

## 4. Resultados

### 4.1 Piloto instrumental

O piloto cobriu 10 submissões 10-K da SEC do segundo trimestre de 2026. O Arelle
completou duas execuções por submissão, e os logs confirmaram EFM, SEC Inline
Transforms e Xule/DQCRT nas 20 execuções. Os 10 pares foram equivalentes após
normalização.

O piloto é um conjunto independente de calibração do segundo trimestre de 2026;
seus resultados não foram agregados à amostra principal do primeiro trimestre.

A primeira execução produziu 15 entradas de aviso/erro (14 avisos e um erro).
Separar as entradas agrupadas em referências individuais e deduplicar alertas
idênticos resultou em 198 observações candidatas: 184 fatos ocultos elegíveis para
transformação, seis fatos ocultos sem referência, seis usos de conceitos
depreciados, uma ocorrência DQC de valor negativo e um erro de importação de
namespace no esquema. São observações do validador, e não classes de defeito
confirmadas por humanos.

**Quadro 4.1.** Observações candidatas extraídas dos logs do piloto.

| Observação candidata | Contagem | Proporção das observações do piloto |
|---|---:|---:|
| Fatos ocultos elegíveis para transformação | 184 | 92,93% |
| Fatos ocultos sem referência | 6 | 3,03% |
| Usos de conceitos depreciados | 6 | 3,03% |
| Ocorrência DQC de valor negativo | 1 | 0,51% |
| Erro de importação de namespace no esquema | 1 | 0,51% |
| **Total de observações candidatas** | **198** | **100,00%** |

As proporções estão arredondadas e usam 198 como denominador; são contagens
descritivas do piloto, e não estimativas de prevalência por formulário.

### 4.2 Resultados do estudo principal

A amostra principal compreende 100 formulários 10-K da SEC do primeiro trimestre
de 2026, sorteados aleatoriamente entre 4.262 formulários elegíveis com seed fixa.
O Arelle 2.45.3, configurado com o disclosure system `efm-blocking`, as regras EFM
v78, o SEC Inline Transforms e o Xule/DQCRT, completou duas execuções para cada
formulário (200 execuções no total). Todas as execuções retornaram código zero e
ativaram os três plugins. Atividade DQCRT foi registrada em 194 das 200 execuções;
três formulários não produziram esse registro em nenhuma das duas execuções.

Noventa e nove dos 100 pares de formulários foram equivalentes após normalização.
A única divergência restante (formulário 87) difere apenas na ordem das sentenças
que enumeram membros dimensionais; códigos de mensagem, severidade e referências
são idênticos. Duas fontes mecânicas de variação foram removidas pela normalização
antes dessa comparação: a ordem dos membros dentro de propriedades com valor de
conjunto e a ordem das enumerações de conceitos dentro das mensagens.

A primeira execução produziu 4.547 entradas de log de aviso/erro. Separar as
entradas agrupadas em referências individuais e deduplicar alertas idênticos
resultou em 10.764 observações (4.153 avisos e 6.611 erros) em 30 tipos distintos
de mensagem. Noventa e seis formulários produziram ao menos uma observação.

**Quadro 4.2.** Tipos de mensagem mais frequentes na amostra principal.

```{=latex}
\begin{center}
\footnotesize
\begin{tabular}{@{}>{\raggedright\arraybackslash}p{8.6cm}rrr@{}}
\toprule
Código de mensagem & Ocorrências & Proporção & Formulários \\
\midrule
\codecell{EFM.6.05.42} (conceito depreciado) & 2.646 & 24,58\% & 74 \\
\codecell{ix11.12.1.2:missingReferences} & 2.374 & 22,05\% & 3 \\
\codecell{xbrldie:ExplicitMemberNotExplicitDimensionError} & 2.216 & 20,59\% & 3 \\
\codecell{EFM.5.02.05.14.hidden-fact-eligible-for-transform} & 1.356 & 12,60\% & 83 \\
\codecell{xbrldie:ExplicitMemberUndefinedQNameError} & 1.017 & 9,45\% & 3 \\
\codecell{EFM.6.12.03} (elemento fora da apresentação) & 851 & 7,91\% & 3 \\
\codecell{EFM.5.02.05.14.hidden-fact-not-referenced} & 121 & 1,12\% & 13 \\
Outros 23 códigos & 183 & 1,70\% & --- \\
\bottomrule
\end{tabular}
\end{center}
```

Quatro códigos observados em apenas três formulários respondem por 6.458
observações (60,0% do total). As proporções por ocorrência, portanto, superestimam
o alcance populacional desses alertas, razão pela qual a seção seguinte reporta a
prevalência por formulário e os intervalos por bootstrap agrupado ao lado delas.

### 4.3 Confiabilidade entre codificadores

Os 30 tipos de mensagem foram classificados independentemente por dois
codificadores, um de engenharia de software e um de contabilidade e auditoria
financeira. Ambos receberam o mesmo guia, com as onze categorias, exemplos
resolvidos e regras para os casos confusos, e cada um recebeu apenas a própria
planilha. A codificação foi feita no nível do tipo de mensagem porque a taxonomia
é determinada pela regra: no piloto, toda ocorrência de um dado código recebeu a
mesma categoria.

Os codificadores concordaram em 28 dos 30 códigos (93,33% de concordância
observada). O kappa de Cohen foi 0,918 (IC bootstrap 95% 0,789–1,000), acima do
limiar de 0,61 fixado para H3. A concordância esperada ao acaso foi 0,184, e os
codificadores usaram os rótulos de categoria com a mesma frequência relativa
(Quadro 4.3), de modo que o kappa alto não é artefato de distribuição marginal
enviesada. Nenhum texto de justificativa se repetiu entre as planilhas, o que
sustenta a independência das duas codificações.

**Quadro 4.3.** Rótulos usados por cada codificador.

| Classe | Codificador A | Codificador B |
|---|---:|---:|
| `ESTRUTURA_SCHEMA` | 9 | 9 |
| `TAXONOMIA_CONCEITO` | 3 | 3 |
| `DIMENSIONAL` | 2 | 2 |
| `IXBRL_EXIBICAO` | 2 | 2 |
| `CONSISTENCIA` | 2 | 2 |
| `TIPO_FORMATO` | 1 | 1 |
| `CALCULO` | 5 | 3 |
| `REGRA_SEMANTICA` | 6 | 8 |
| **Total** | **30** | **30** |

Dois códigos foram classificados de forma diferente: `DQC.US.0015.5496` e
`DQC.US.0099.9533`. Em ambos, o codificador A escolheu `CALCULO` e o codificador
B escolheu `REGRA_SEMANTICA`. A adjudicação aplicou as regras de decisão do guia:
o primeiro código trata de um valor negativo, logo é uma regra sobre o sinal do
valor, e o segundo trata de uma relação esperada e não de uma divergência
aritmética, pois nenhuma soma é violada. Ambos foram, portanto, adjudicados como
`REGRA_SEMANTICA`. Os dois códigos respondem por três das 10.764 observações, de
modo que a adjudicação não altera os resultados substantivos.

### 4.4 Classes de defeito

O Quadro 4.4 reporta a distribuição das 10.764 observações sob a classificação
adjudicada.

**Quadro 4.4.** Distribuição das ocorrências e prevalência por classe.

```{=latex}
\begin{center}
\resizebox{\textwidth}{!}{%
\begin{tabular}{@{}lrrllrrl@{}}
\toprule
Classe & Ocorrências & Proporção & IC 95\% (prop.) & Formulários & Prevalência & IC 95\% (prev.) \\
\midrule
\texttt{ESTRUTURA\_SCHEMA} & 3.380 & 31,40\% & 0,40--40,71\% & 9 & 9,38\% & 5,01--16,87\% \\
\texttt{DIMENSIONAL} & 3.233 & 30,04\% & 0,00--43,58\% & 3 & 3,12\% & 1,07--8,79\% \\
\texttt{TAXONOMIA\_CONCEITO} & 2.648 & 24,60\% & 10,50--63,32\% & 75 & 78,12\% & 68,86--85,22\% \\
\texttt{IXBRL\_EXIBICAO} & 1.477 & 13,72\% & 5,41--37,84\% & 83 & 86,46\% & 78,20--91,91\% \\
\texttt{CALCULO} & 11 & 0,10\% & 0,00--0,45\% & 3 & 3,12\% & 1,07--8,79\% \\
\texttt{REGRA\_SEMANTICA} & 9 & 0,08\% & 0,00--0,36\% & 3 & 3,12\% & 1,07--8,79\% \\
\texttt{CONSISTENCIA} & 4 & 0,04\% & 0,00--0,06\% & 2 & 2,08\% & 0,57--7,28\% \\
\texttt{TIPO\_FORMATO} & 2 & 0,02\% & 0,00--0,10\% & 1 & 1,04\% & 0,18--5,67\% \\
\texttt{FORMULA}, \texttt{EXTENSAO}, \texttt{NAO\_CLASSIFICAVEL} & 0 & 0,00\% & --- & 0 & 0,00\% & 0,00--3,85\% \\
\bottomrule
\end{tabular}}
\end{center}
```

As proporções usam as 10.764 observações como denominador; a prevalência usa os
96 formulários que produziram ao menos uma observação. Os intervalos das
proporções reamostram formulários, e não observações, porque os códigos são
fortemente agrupados em poucos formulários.

Duas leituras da prevalência divergem. No nível da ocorrência,
`ESTRUTURA_SCHEMA` é a maior classe (31,40%), seguida de perto por `DIMENSIONAL`
(30,04%). No nível do formulário, `IXBRL_EXIBICAO` alcança 86,46% dos formulários
e `TAXONOMIA_CONCEITO` alcança 78,12%, enquanto `ESTRUTURA_SCHEMA` aparece em
apenas 9,38% e `DIMENSIONAL` em 3,12%. A divergência é produzida pela
concentração: os quatro códigos por trás de `ESTRUTURA_SCHEMA` e `DIMENSIONAL`
ocorrem em três formulários, mas respondem por 6.458 observações. Uma classe que
domina a contagem pode, portanto, ser rara entre os formulários, e o inverso
também vale.

### 4.5 Hipóteses

- **H1 (Estrutural é a classe mais prevalente): parcialmente sustentada.**
  Sustenta-se no nível da ocorrência (31,40% contra 30,04% de `DIMENSIONAL`), mas
  os intervalos de confiança se sobrepõem quase completamente e a ordenação não se
  sustenta no nível do formulário (9,38% contra 86,46% de `IXBRL_EXIBICAO`).
- **H2 (Estrutural/Esquema mais Tipo/Formato superam as demais classes): não
  sustentada.** As duas classes somam 31,42% das observações, contra 68,58% das
  demais classes.
- **H3 (kappa $\ge$ 0,61 entre codificadores): sustentada.** O kappa de Cohen foi
  0,918 (IC 95% 0,789–1,000) nos 30 tipos de mensagem, com duas divergências
  adjudicadas conforme descrito na Seção 4.3.
- **H4 (duas execuções produzem logs normalizados equivalentes): sustentada.**
  99 de 100 pares de formulários foram equivalentes após normalização; a única
  divergência se limita à ordenação de sentenças dentro de uma mensagem, com
  códigos, severidade e referências idênticos.

## 5. Discussão

### 5.1 Confiabilidade do instrumento

O piloto sustenta a repetibilidade técnica do pipeline de validação configurado:
os 10 formulários produziram logs normalizados equivalentes em duas execuções. A
normalização, portanto, removeu variação operacional sem remover os achados
substantivos usados nessa comparação. A amostra principal confirma isso em maior
escala: 99 dos 100 pares foram equivalentes, e a única divergência ficou confinada
à ordem de sentenças dentro de uma mensagem.

Esse resultado tem consequência metodológica para quem mede a saída de
validadores. Duas fontes mecânicas de variação — a ordem dos membros dentro de
propriedades com valor de conjunto e a ordem das enumerações de conceitos dentro
das mensagens — inicialmente fizeram quatro formulários parecerem não
determinísticos. Uma comparação ingênua de hashes brutos de log teria reportado
96% de determinismo e atribuído a diferença ao motor de regras. A inspeção das
entradas reais mostrou que códigos, severidade e referências eram idênticos em
todos os casos. A lição é que afirmações de reprodutibilidade sobre validadores
baseados em regras precisam especificar sua normalização, porque a *construção*
da mensagem pode variar enquanto o *conteúdo* não varia.

### 5.2 Medição: entradas, ocorrências e prevalência

A distinção entre 15 entradas de log e 198 ocorrências referenciadas no piloto, e
entre 4.547 entradas e 10.764 observações na amostra principal, é central neste
estudo. Uma mensagem agrupada do validador refere-se a muitos fatos, de modo que
contar apenas entradas subestima o volume de achados por um fator de dois ou mais.
Por outro lado, contar apenas ocorrências superestima o alcance de uma regra:
quatro códigos presentes em três formulários respondem por 6.458 observações, o
que equivale a 60,0% do total.

As duas medidas respondem a perguntas diferentes e podem inverter a ordenação das
classes. `ESTRUTURA_SCHEMA` lidera as ocorrências com 31,40%, mas aparece em
apenas 9,38% dos formulários, enquanto `IXBRL_EXIBICAO` aparece em 86,46% dos
formulários com 13,72% das ocorrências. Reportar apenas proporções por ocorrência
descreveria a anatomia de poucos formulários muito ruidosos; reportar apenas a
prevalência por formulário esconderia com que frequência cada regra dispara. É por
isso que o protocolo fixou ambas as medidas previamente e que os intervalos das
proporções reamostram formulários, e não observações.

### 5.3 Comparação com a literatura de adoção

O estudo base organiza as barreiras do setor público em dimensões técnica,
organizacional, institucional e de recursos, e afirma que garantir acurácia,
completude e consistência dos dados tagueados exige validação robusta e garantia
de qualidade (Skrypnyk & Ivanovych, 2026). Nossos resultados dão forma mensurável
a essa afirmação e também a qualificam.

*Complexidade da taxonomia.* O estudo base trata a complexidade da taxonomia como
barreira técnica. Nossos dados a mostram como o segundo achado mais disseminado na
prática: os alertas de conceito depreciado (`EFM.6.05.42`) alcançam 78,12% dos
formulários, a maior prevalência por formulário entre as classes de regra. A
gestão de taxonomia não é, portanto, apenas um problema de projeto no momento da
adoção, mas um problema recorrente de manutenção: conceitos depreciados por uma
versão da taxonomia continuam aparecendo em formulários muito depois da versão.
Isso se conecta ao problema de aderência documentado por Valentinetti e Rea
(2011), que examinaram se as taxonomias nacionais correspondiam à prática de
reporte existente; nossa evidência sugere que a incompatibilidade persiste
dinamicamente à medida que as taxonomias evoluem.

*Integração com sistemas legados.* O estudo base identifica a integração com
sistemas legados de gestão financeira como barreira técnica. Nossos achados
estruturais (`ESTRUTURA_SCHEMA`, 31,40% das observações) são consistentes com
problemas de geração: elementos usados sem relação de apresentação, fatos sem
definição de esquema, declarações `roleRef` ausentes em linkbases e namespaces
referenciados sem importação. Não são erros de julgamento sobre significado
contábil; são artefatos da cadeia de ferramentas que produz a instância, o que
sustenta o argumento de que integração legada e ferramental de submissão fazem
parte da cadeia causal.

*Validade do enquadramento de barreiras.* Cordery et al. (2019) descreveram o
XBRL como "uma solução à procura de um problema" ao explicar a não adoção. Nossos
dados sugerem uma formulação mais precisa para quem adota: o problema que o padrão
resolve (legibilidade por máquina) é real, mas a carga de defeito residual é
distribuída de forma desigual. A maioria dos formulários carrega poucos achados,
enquanto um número pequeno carrega milhares. Um modelo de barreiras que trata
"qualidade de dados" como fraqueza organizacional uniforme alocaria mal o esforço
de correção; a evidência aponta para um problema concentrado e ligado ao
ferramental.

*Dimensões organizacional e institucional.* Nosso desenho não pode testar as
barreiras organizacionais ou institucionais, pois observamos artefatos e não
organizações. Henderson et al. (2012) modelaram determinantes de adoção e Doolin e
Troshani (2007) examinaram a adoção organizacional; ambos operam em um nível que
nossos dados não alcançam. O que podemos afirmar é que o padrão de achados é
compatível com o relato deles: se a capacidade de adoção varia entre emissores, os
artefatos resultantes devem variar em qualidade, e a concentração é justamente o
que essa variação pareceria do lado do validador.

### 5.4 Implicações para a prática

Para os emissores, o sinal acionável está no nível da regra, e não da classe.
Duas verificações afetam a maioria dos formulários (tratamento de fatos ocultos,
86,46%, e conceitos depreciados, 78,12%), e ambas são mecanicamente detectáveis
antes da submissão. Um emissor que corrigisse apenas essas duas removeria os
achados que afetam a maior parcela das submissões.

Para reguladores e construtores de ferramentas, o resultado de concentração
argumenta em favor da triagem por formulário e não por contagem de regras. Um
pipeline que mostra "esta submissão produziu 2.216 erros dimensionais" é mais
informativo do que um que reporta a mesma regra disparando duas vezes.

Para pesquisadores, o desenho de confiabilidade importa tanto quanto a taxonomia.
Codificar no nível do tipo de mensagem produziu um kappa defensável em 30
unidades; codificar no nível da ocorrência teria produzido um coeficiente muito
mais alto e sem significado, porque disparos idênticos de regra não são
julgamentos independentes.

### 5.5 Relação com o piloto

O piloto é uma verificação de medição e repetibilidade, não um teste de H1 ou H2.
Suas 198 observações não devem ser lidas como defeitos confirmados nem como
estimativa de prevalência: vêm de dez formulários cuja taxonomia ainda estava em
calibração, e o primeiro par de planilhas do piloto precisou ser descartado porque
as respostas foram reutilizadas. A amostra principal, com codificação
independente, é a base das afirmações substantivas deste artigo.

## 6. Ameaças à Validade

As ameaças são organizadas conforme a divisão macro da metodologia científica
(construto, interna, conclusão e externa), seguindo a estrutura recomendada por
Basili et al. (1996) e Colaço Júnior (2025, cap. 8).

### 6.1 Validade de Construção

- **Achados como proxies:** achados EFM/Xule são proxies de problemas acionados
  por regra, e não de defeitos contábeis de referência. A classificação foi feita
  no nível do tipo de mensagem, o que assume que uma regra sempre descreve o mesmo
  tipo de problema; o piloto sustentou essa suposição em dez formulários.
- **Unidade de análise:** a decisão de codificar no nível do tipo de mensagem
  (30 unidades) em vez do nível da ocorrência (10.764 unidades) evita inflar
  artificialmente a concordância, mas reduz o número de unidades para a estimação
  do kappa.

### 6.2 Validade Interna

- **Configuração do instrumento:** os resultados dependem do Arelle 2.45.3, das
  versões registradas do EFM e dos plugins e das regras de normalização e
  deduplicação. O resultado de repetibilidade se aplica apenas à configuração
  testada.
- **Determinismo do validador:** a normalização removeu variação mecânica de
  ordenação (membros de conjuntos, enumerações de conceitos). Uma comparação
  ingênua de hashes brutos teria reportado determinismo menor; a inspeção
  confirmou que códigos, severidade e referências eram idênticos.

### 6.3 Validade de Conclusão

- **Estimação do kappa:** o kappa foi estimado em 30 tipos de mensagem, e não
  em 10.764 ocorrências. A estimativa descreve, portanto, a confiabilidade das
  regras de classificação, e seu intervalo é amplo porque o número de unidades
  codificadas é pequeno.
- **Confiabilidade da codificação do piloto:** o primeiro par de planilhas do
  piloto, devolvido em 27 de novembro de 2026, continha as mesmas categorias e
  textos de justificativa idênticos nas 198 linhas, o que indica respostas
  reutilizadas. Esse par não foi usado para reportar kappa; a confiabilidade foi
  estimada nas planilhas de códigos descritas na Seção 4.3.

### 6.4 Validade Externa

- **Escopo da amostra:** a amostra cobre 100 formulários 10-K da SEC do primeiro
  trimestre de 2026; não sustenta generalização para outros tipos de formulário,
  períodos, validadores ou jurisdições.
- **Concentração de observações:** quatro códigos concentrados em três
  formulários respondem por 60,0% das observações, de modo que as proporções por
  ocorrência são sensíveis a poucas submissões.
- **Escopo da análise de sensibilidade:** a comparação planejada com o perfil
  `efm` (não bloqueante) não foi executada. Os achados reportados descrevem,
  portanto, apenas a configuração bloqueante, e o estudo não pode afirmar quantos
  achados adicionais o perfil não bloqueante revelaria.

## 7. Reprodutibilidade e Disponibilidade de Dados

Todos os artefatos necessários para repetir o estudo são mantidos com o
manuscrito.

- **Pipeline:** `Executar_Piloto_SEC.py` executa seleção, download, validação
  dupla, extração e deduplicação. `Analisar_Codificacoes_XBRL.py` calcula kappa,
  frequências por classe e intervalos. Ambos são cobertos por testes automatizados.
- **Proveniência:** cada pacote XBRL é registrado com seu hash SHA-256, URL de
  origem e logs de validação em `amostra_principal_SEC/manifest.json` e
  `piloto_SEC/manifest.json`. O manifesto também registra a versão do Arelle, a
  versão do Python e os commits dos plugins, de modo que a configuração exata pode
  ser reconstruída.
- **Instrumento:** o guia de codificação (`Guia_Codificador_XBRL_v0.1.md`), as
  duas planilhas cegas e a planilha adjudicada são fornecidos, o que permite
  auditar a análise de confiabilidade linha a linha.
- **Fonte de dados:** os formulários são arquivos públicos do EDGAR da SEC.
  Redistribuímos apenas saídas derivadas (logs, contagens, planilhas) e não
  hospedamos novamente os pacotes originais.
- **Licenciamento:** os formulários da SEC são de domínio público; o Arelle e os
  plugins mantêm suas próprias licenças, que são citadas por commit em vez de
  redistribuídas.

## 8. Conclusão

O estudo responde às quatro perguntas de pesquisa com um pipeline reprodutível e
uma classificação auditável. A PQ1 é respondida por oito classes efetivamente
observadas na amostra, com ausência de `FORMULA`, `EXTENSAO` e
`NAO_CLASSIFICAVEL`. A PQ2 tem duas respostas que precisam ser reportadas juntas:
achados estruturais/esquema dominam a contagem de ocorrências (31,40%), enquanto a
exposição Inline XBRL domina os formulários (86,46%). A PQ3 é respondida por
kappa = 0,918 (IC 95% 0,789–1,000) nos 30 tipos de mensagem. A PQ4 é respondida
por 99 de 100 pares de formulários equivalentes após normalização, com a única
divergência limitada à ordenação de sentenças dentro de uma mensagem.

Três conclusões decorrem disso. Primeiro, os achados de validação XBRL em
formulários 10-K da SEC são dominados por um pequeno número de regras, e não por
um pequeno número de classes: 74 formulários trazem alertas de conceito
depreciado e 83 trazem alertas de fato oculto, o que faz dessas as verificações
com alcance populacional. Segundo, contagens por ocorrência e prevalência por
formulário podem ordenar as classes de forma quase inversa, porque poucos
formulários emitem milhares de achados; estudos que reportam apenas uma das duas
medidas correm o risco de descrever a anatomia de poucos formulários ou uma
distribuição que nenhum formulário individual experimenta. Terceiro, o próprio
validador é quase determinístico quando artefatos mecânicos de ordenação são
normalizados, de modo que diferenças entre execuções não devem ser atribuídas ao
motor de regras sem verificar a construção das mensagens.

Trabalhos futuros devem replicar o desenho em outros tipos de formulário e
trimestres, comparar `efm` com `efm-blocking` em escala e investigar os três
formulários que respondem pela maior parte do volume de observações para
determinar se refletem problemas de ferramental de submissão, e não erros isolados
do preparador.

## Agradecimentos

Os autores agradecem ao segundo codificador, profissional de auditoria financeira,
pela classificação independente dos 30 tipos de mensagem.

## Declarações

- **Conflito de interesses:** os autores declaram não haver interesses
  concorrentes.
- **Contribuição dos autores:** V. C. S. de Melo concebeu o estudo, implementou o
  pipeline, coletou e analisou os dados e redigiu o manuscrito; F. G. Rocha e
  M. Colaco Junior supervisionaram o estudo e revisaram o manuscrito. O segundo
  codificador realizou a classificação independente e revisou o guia de
  codificação.
- **Financiamento:** Não houve financiamento externo para este estudo. Os autores não receberam apoio financeiro de agências de fomento, entidades comerciais ou setores sem fins lucrativos para a realização desta pesquisa.
- **Disponibilidade de dados:** dados derivados, logs, manifestos e planilhas de
  codificação estão disponíveis conforme descrito na Seção 7.

## Referências

### Fontes acadêmicas

BALDWIN, A. A.; BROWN, C. E.; TRINKLE, B. S. XBRL: An impacts framework and
research challenge. **Journal of Emerging Technologies in Accounting**, v. 3,
n. 1, p. 97–116, 2006. DOI: 10.2308/jeta.2006.3.1.97.

BASILI, V. R.; CALDIERA, G.; ROMBACH, H. D. The Goal Question Metric approach.
In: **Encyclopedia of Software Engineering**, v. 1, p. 528–532, 1994.

BASILI, V. R.; SELBY, R. W.; HUTCHENS, D. H. Experimentation in software
engineering. **IEEE Transactions on Software Engineering**, v. 12, n. 7,
p. 733–743, 1986.

BASILI, V. R. The role of experimentation in software engineering: Past,
current, future. In: **Proceedings of the 18th International Conference on
Software Engineering (ICSE 1996)**, p. 442–449, 1996. DOI: 10.1109/ICSE.1996.493416.

BOVEE, M.; ETTREDGE, M. L.; SRIVASTAVA, R. P.; VASARHELYI, M. A. Does the year
2000 XBRL taxonomy accommodate current business financial-reporting practice?
**Journal of Information Systems**, v. 16, n. 2, p. 165–182, 2002.
DOI: 10.2308/jis.2002.16.2.165.

CORDERY, C. J.; FOWLER, C. J.; MUSTAFA, K. A solution looking for a problem:
Factors associated with the non-adoption of XBRL. **British Accounting Review**,
v. 51, n. 1, p. 49–59, 2019. DOI: 10.1016/j.bar.2018.09.002.

COLAÇO JÚNIOR, M. **IA para a Galera Toda: Agentes e Inovação Experimental Sem
Código**. Amazon Publishing, 2025. ISBN 978-65-01-24603-1. Capítulo 8.

COLACO JUNIOR, M.; COLACO, M. Evaluation of a process for the experimental
development of data mining, AI, and data science applications aligned with the
strategic planning. **ResearchGate**, 2026. Disponível em:
https://www.researchgate.net/publication/365842363_EVALUATION_OF_A_PROCESS_FOR_THE_EXPERIMENTAL_DEVELOPMENT_OF_DATA_MINING_AI_AND_DATA_SCIENCE_APPLICATIONS_ALIGNED_WITH_THE_STRATEGIC_PLANNING.

DEBRECENY, R.; FELDEN, C.; OCHOCKI, B.; PIECHOCKI, M.; PIECHOCKI, R. XBRL for
interactive data: Engineering the information value chain. **International
Journal of Digital Accounting Research**, v. 5, n. 9, p. 1–51, 2005.
DOI: 10.4192/1577-8517-v5_1.

DOOLIN, B.; TROSHANI, I. Organizational adoption of XBRL. **Electronic
Markets**, v. 17, n. 3, p. 199–209, 2007. DOI: 10.1080/10196780701503195.

DUNNE, T.; HELLIAR, C.; LYMER, A.; MOUSA, R. Stakeholder engagement in internet
financial reporting: The diffusion of XBRL in the UK. **British Accounting
Review**, v. 45, n. 3, p. 167–182, 2013. DOI: 10.1016/j.bar.2013.06.012.

HENDERSON, D.; SHEETZ, S. D.; TRINKLE, B. S. The determinants of
inter-organizational and internal in-house adoption of XBRL: A structural
equation model. **International Journal of Accounting Information Systems**,
v. 13, n. 2, p. 109–140, 2012. DOI: 10.1016/j.accinf.2012.02.001.

SKRYPNYK, M.; IVANOVYCH, V. Integration of XBRL technology in public sector
financial reporting: Implementation barriers and best practices. **Journal of
Applied Computer Science & Mathematics**, v. 20, n. 1 (40), p. 10–19, 2026.
DOI: 10.4316/JACSM.202601002.

TROSHANI, I.; RAO, S. Drivers and inhibitors to XBRL adoption: A qualitative
approach to build a theory in under-researched areas. **International Journal of
E-Business Research**, v. 3, n. 4, p. 98–111, 2007.
DOI: 10.4018/jebr.2007100106.

TROSHANI, I.; ROWBOTTOM, N.; LYMER, A. Drivers of XBRL adoption: An
institutional theory perspective. **Managerial Auditing Journal**, v. 33,
n. 8/9, p. 756–777, 2018. DOI: 10.1108/MAJ-03-2017-1530.

VALENTINETTI, D.; REA, M. A. Adopting XBRL in Italy: Early evidence of fit
between Italian GAAP taxonomy and current reporting practices of Italian listed
companies. **International Journal of Accounting Information Systems**, v. 12,
n. 4, p. 345–362, 2011. DOI: 10.1016/j.accinf.2011.09.001.

### Software, normas e documentação técnica

ARELLE. **Arelle XBRL processor** (Versão 2.45.3) [Software]. 2026.
Disponível em: https://github.com/Arelle/Arelle.

ARELLE. **Arelle-EDGAR: SEC EFM validation and Inline XBRL transformations**
(Commit 4891c4c) [Software]. 2026. Disponível em: https://github.com/Arelle/EDGAR.

DATA QUALITY COMMITTEE. **US GAAP financial reporting taxonomy rules and
guidance**. XBRL US, 2026. Disponível em:
https://xbrl.us/data-quality/rules-guidance/.

DATA QUALITY COMMITTEE. **dqc_us_rules** (Commit 819f102) [Software]. 2026.
Disponível em: https://github.com/DataQualityCommittee/dqc_us_rules.

U.S. SECURITIES AND EXCHANGE COMMISSION. **EDGAR Filer Manual, Volume II: EDGAR
filing**, Release 26.3 (EFM v78). Washington, DC: SEC, 2026. Disponível em:
https://www.sec.gov/files/edgar/filermanual/edgarfm-vol2-v78.pdf. Acesso em:
9 dez. 2026.

U.S. SECURITIES AND EXCHANGE COMMISSION. **Structured data: XBRL and Inline XBRL
resources**. 2026. Disponível em:
https://www.sec.gov/data-research/structured-data.

U.S. SECURITIES AND EXCHANGE COMMISSION. **Accessing EDGAR data**. 2026.
Disponível em: https://www.sec.gov/os/accessing-edgar-data.

XBRL US. **XULE: An open-source XBRL rule processor**. 2026. Disponível em:
https://xbrl.us/xule/.
