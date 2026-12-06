# Guia de codificação independente — XBRL

**Versão:** 0.1, provisória para calibração do piloto.

## Instruções

1. Classifique cada linha do CSV com exatamente uma categoria principal.
2. Baseie a decisão no código, mensagem e dados da referência; a severidade
   `warning`/`error` é uma informação separada, não uma categoria.
3. Use `NAO_CLASSIFICAVEL` se a evidência não permitir uma decisão e explique
   brevemente a dúvida em `rationale`.
4. Preencha apenas sua própria planilha. Não compare nem discuta decisões com o
   outro codificador antes de devolver os dois arquivos.
5. Não altere `occurrence_id`; ele permite comparar as planilhas depois.

## Como decidir sem avaliar a contabilidade

Você não precisa decidir se os números financeiros da empresa estão corretos
e não precisa ser contador. A tarefa é apenas identificar que tipo de alerta
técnico o validador XBRL descreve.

Para cada linha:

1. Leia `message_code` e `message` para entender o que o validador apontou.
2. Use `fact_concept`, `file` e `line` como contexto adicional, se necessário.
3. Escolha a categoria que melhor descreve o tipo do alerta, usando a tabela
   abaixo. `severity` informa se o alerta é warning/error, mas não determina a
   categoria.
4. Se a mensagem continuar incompreensível ou não couber com segurança em uma
   categoria, selecione `NAO_CLASSIFICAVEL` e explique a dúvida em `rationale`.

Atalhos para encontrar a categoria: XML, schema, namespace, contexto ou unidade
apontam para estrutura; fato oculto ou exibição Inline XBRL aponta para
`IXBRL_EXIBICAO`; valor incompatível com formato aponta para `TIPO_FORMATO`;
regra de negócio/DQC aponta para `REGRA_SEMANTICA`; divergência entre fatos ou
períodos aponta para `CONSISTENCIA`. Para os demais casos, consulte a definição
completa na tabela e não adivinhe quando a evidência for insuficiente.

## Categorias

| Código | Categoria | Regra de decisão |
|---|---|---|
| `ESTRUTURA_SCHEMA` | Estrutura ou esquema | Problema de XML/XSD, importação de namespace, contexto, unidade ou estrutura básica da instância. |
| `IXBRL_EXIBICAO` | Inline XBRL, exibição e fatos ocultos | Posicionamento, visibilidade ou referência de fatos em `ix:hidden`. |
| `TAXONOMIA_CONCEITO` | Seleção/versão de conceito | Conceito obsoleto ou incompatível com a versão da taxonomia. |
| `TIPO_FORMATO` | Tipo ou formato | Valor lexical incompatível com o tipo/formato declarado; não classifique aqui apenas por uma regra semântica rejeitar o sinal. |
| `CALCULO` | Cálculo | Relação aritmética entre fatos, totais e componentes. |
| `FORMULA` | Fórmula | Falha de uma fórmula ou assertiva XBRL Formula explicitamente declarada; não use para uma regra DQC de negócio. |
| `DIMENSIONAL` | Dimensional | Eixo, membro ou combinação dimensional inválida. |
| `EXTENSAO` | Taxonomia de extensão | Definição, relacionamento ou uso indevido de estruturas próprias do emissor, exceto erro puramente sintático de schema. |
| `REGRA_SEMANTICA` | Regra semântica/DQC | Regra de negócio ou de qualidade dos dados que avalia significado, sinal ou relação esperada de fatos. |
| `CONSISTENCIA` | Consistência | Divergência entre fatos relacionados, períodos, contextos ou representações duplicadas. |
| `NAO_CLASSIFICAVEL` | Não classificável | Evidência insuficiente ou regra fora das categorias acima. |

## Exemplos fictícios de preenchimento

Os exemplos abaixo são inventados. Use-os para entender o formato da resposta,
não como rótulos automáticos: leia a mensagem de cada ocorrência e escolha a
categoria que a evidência sustenta.

| Código | Mensagem fictícia (resumo) | Por que é desta categoria | classification | rationale de exemplo |
|---|---|---|---|---|
| `ESTRUTURA_SCHEMA` | "Element attribute substitutionGroup value error: xbrldt:hypercubeItem, Namespace is not defined by an import or include element" | O problema está na composição do schema, não no valor de um fato | `ESTRUTURA_SCHEMA` | Namespace usado no schema sem import/include declarado. |
| `IXBRL_EXIBICAO` | "12 fact(s) appearing in ix:hidden were not referenced by any -sec-ix-hidden style property" | Trata de fato oculto e sua referência de exibição | `IXBRL_EXIBICAO` | Alerta sobre fato em ix:hidden sem referência de exibição. |
| `TAXONOMIA_CONCEITO` | "Concept ComputerSoftwareIntangibleAssetMember in us-gaap/2025 was deprecated as of 2026 and should not be used" | O conceito existe, mas está obsoleto na versão da taxonomia | `TAXONOMIA_CONCEITO` | Uso de conceito depreciado na taxonomia vigente. |
| `TIPO_FORMATO` | "Value '12.3.4' is not a valid decimal for us-gaap:Assets" | O texto não é um número válido para o tipo declarado | `TIPO_FORMATO` | Valor lexical incompatível com o tipo decimal do elemento. |
| `CALCULO` | "Assets (8,818,000,000) is not equal to Current Assets (713,000,000) + Noncurrent Assets (988,000,000)" | Compara um total com a soma dos seus componentes | `CALCULO` | Total diverge da soma dos componentes da relação de cálculo. |
| `FORMULA` | "Assertion failed: us-gaap:Assets must be greater than 0 (XBRL Formula)" | Falha de uma fórmula/assertiva formal declarada no linkbase | `FORMULA` | Assertiva XBRL Formula explicitamente declarada não foi satisfeita. |
| `DIMENSIONAL` | "Context c126 explicit dimension srt:StatementGeographicalAxis member country:HK is not a global member item" | O problema é o membro/eixo dimensional usado no contexto | `DIMENSIONAL` | Membro dimensional não é válido para o eixo informado. |
| `EXTENSAO` | "Extension element xyz:AdjustedMetric is used in a calculation but is not defined in the filer's schema" | O problema está na estrutura criada pelo emissor | `EXTENSAO` | Uso indevido de elemento de extensão do emissor. |
| `REGRA_SEMANTICA` | "us-gaap:OtherExpenses has a value of -23,935 which is less than zero. This element should not have a negative value." | Regra de negócio avalia o significado/sinal do valor | `REGRA_SEMANTICA` | Regra de negócio/DQC rejeita valor negativo para o conceito. |
| `CONSISTENCIA` | "The value of us-gaap:Revenues in the statement differs from the value reported in the notes for the same period" | O mesmo fato aparece divergente em representações relacionadas | `CONSISTENCIA` | Mesmo fato com valores divergentes entre representações. |
| `NAO_CLASSIFICAVEL` | "Validation terminated with an internal rule error in module X" | A mensagem não descreve o defeito de forma classificável | `NAO_CLASSIFICAVEL` | Mensagem não fornece evidência suficiente para escolher categoria. |

### Como diferenciar os casos que mais confundem

- **`TIPO_FORMATO` vs `REGRA_SEMANTICA`:** se o valor é aceito como número mas a
  regra reclama do sinal, da faixa ou do significado, é `REGRA_SEMANTICA`. Se o
  valor não pode nem ser lido no tipo declarado, é `TIPO_FORMATO`.
- **`CALCULO` vs `CONSISTENCIA`:** `CALCULO` compara um total com seus
  componentes na mesma relação de cálculo. `CONSISTENCIA` compara o mesmo fato
  entre lugares, períodos, contextos ou representações diferentes.
- **`FORMULA` vs `REGRA_SEMANTICA`:** regras DQC (`DQC.US.*`) são
  `REGRA_SEMANTICA`, mesmo quando verificam uma soma. `FORMULA` fica reservada
  para assertivas XBRL Formula declaradas.
- **`DIMENSIONAL` vs `ESTRUTURA_SCHEMA`:** se a mensagem cita eixo, membro ou
  combinação dimensional, é `DIMENSIONAL`. Se cita namespace, import/include,
  `roleRef` ou composição do schema, é `ESTRUTURA_SCHEMA`.
- **`EXTENSAO` vs `TAXONOMIA_CONCEITO`:** extensão é sobre estruturas que o
  próprio emissor criou. Conceito/versão é sobre elementos da taxonomia padrão
  que estão obsoletos ou foram escolhidos incorretamente.
- **`IXBRL_EXIBICAO` vs `ESTRUTURA_SCHEMA`:** ambos podem citar um fato ausente
  do schema, mas se a mensagem fala de `ix:hidden`, visibilidade ou referência
  de exibição, é `IXBRL_EXIBICAO`.

Preencha `classification` com o código da categoria. Escreva em `rationale`
uma justificativa curta baseada na mensagem; adapte o texto do exemplo e não
copie justificativas sem verificar a ocorrência real.

## Planilhas de tipos de mensagem da amostra principal

A amostra principal tem 10.764 ocorrências, mas apenas **30 tipos de mensagem**
(`message_code`). Como a categoria depende do tipo de mensagem, a planilha de
codificação tem 30 linhas, uma por tipo.

Colunas da planilha:

| Coluna | O que fazer |
|---|---|
| `message_code` | Identificador do tipo de mensagem. Não altere. |
| `occurrences` | Quantas ocorrências esse tipo gerou na amostra. Não altere. |
| `filings` | Em quantos filings o tipo apareceu. Não altere. |
| `severity_mix` | Quantas vezes apareceu como warning/error. Informação, não categoria. |
| `example_message` | Trecho de uma mensagem real, para você entender o alerta. |
| `classification` | **Preencha** com uma categoria da tabela acima. |
| `rationale` | **Preencha** com uma justificativa curta, usando suas próprias palavras. |

Preencha as 30 linhas e devolva o arquivo. A categoria escolhida será aplicada a
todas as ocorrências daquele tipo de mensagem.

O codebook de trabalho contém uma proposta de interpretação dos códigos do
piloto. Para preservar a classificação independente, os codificadores devem
receber este guia e sua própria planilha, não o crosswalk provisório.
