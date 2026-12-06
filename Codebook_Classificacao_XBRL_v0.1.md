# Codebook provisório para classificação de mensagens XBRL

**Status:** o pesquisador tem autonomia metodologica para conduzir o estudo.
O crosswalk continua provisorio ate a calibracao entre codificadores. Nao
compartilhar este arquivo com os codificadores antes de receber as duas
classificacoes independentes.  
**Base empírica:** logs EFM do piloto SEC 2026 Q2, Arelle 2.45.3, EFM v78
(26.3), SEC Inline Transforms 19.2 e Xule 3.0.30057.

## 1. Unidade de classificação

Uma observação é um fato ou ocorrência de esquema identificado por uma
referência do log. A chave de deduplicação é:

`adsh + messageCode + conceito da regra + QName do fato + arquivo + linha + fragmento + contexto + unidade`

Uma mensagem agrupada pode gerar várias observações quando referencia vários
fatos. Mensagens duplicadas para a mesma chave contam uma vez. Um erro de
esquema sem referência a fato é uma observação de esquema, identificada pelo
arquivo e linha.

O campo `reported_group_size` registra quantos fatos o alerta agrupado
reportou; ele não substitui a contagem das referências individuais. Os arquivos
de codificação contêm apenas observações da primeira execução. A segunda
execução foi usada para repetibilidade, não para duplicar a amostra de
classificação.

## 2. Categorias nominais

Cada codificador seleciona exatamente uma categoria principal. Use
`NAO_CLASSIFICAVEL` quando a mensagem não puder ser enquadrada com as
informações disponíveis e registre a dúvida em `rationale`.

| Código | Categoria | Regra de decisão |
|---|---|---|
| `ESTRUTURA_SCHEMA` | Estrutura ou esquema | XML/XSD inválido, import/include de namespace ausente, ou estrutura básica de instância XBRL inválida. |
| `IXBRL_EXIBICAO` | Inline XBRL, exibição e fatos ocultos | Posicionamento de fatos em `ix:hidden`, visibilidade ou referência de fatos ocultos. |
| `TAXONOMIA_CONCEITO` | Seleção/versão de conceito | Uso de conceito obsoleto ou incompatível com a versão da taxonomia. |
| `TIPO_FORMATO` | Tipo ou formato | Valor lexical incompatível com o tipo/formato declarado; não usar apenas porque uma regra semântica rejeitou o sinal do valor. |
| `CALCULO` | Cálculo | Relação aritmética entre fatos, totais e componentes. |
| `FORMULA` | Fórmula | Falha de uma fórmula ou assertiva XBRL Formula explicitamente declarada; não usar para uma regra DQC de negócio. |
| `DIMENSIONAL` | Dimensional | Eixo, membro ou combinação dimensional inválida. |
| `EXTENSAO` | Taxonomia de extensão | Definição, relacionamento ou uso indevido de conceitos/estruturas próprios do emissor, exceto erro puramente sintático de schema. |
| `REGRA_SEMANTICA` | Regra semântica/DQC | Regra de negócio ou de qualidade dos dados que avalia o significado, sinal ou relação esperada de fatos. |
| `CONSISTENCIA` | Consistência | Divergência entre fatos relacionados, períodos, contextos ou representações duplicadas. |
| `NAO_CLASSIFICAVEL` | Não classificável | Evidência insuficiente ou regra fora das categorias acima. |

As categorias e o mapeamento abaixo são provisórios. A taxonomia será
calibrada com as codificações independentes do piloto, congelada antes da
classificação final da amostra principal e documentada no artigo. A coleta
principal já foi executada antes dessa calibração; essa sequência deve ser
reportada como desvio do procedimento planejado, sem alterar retroativamente
a amostra ou os resultados instrumentais.

## 3. Códigos observados no piloto

| Código | Mensagem observada e evidência | Categoria provisória |
|---|---|---|
| `EFM.5.02.05.14.hidden-fact-eligible-for-transform` | O plugin EFM marca fatos em `ix:hidden` que seriam elegíveis para transformação. O código do plugin emite warning para essa condição. No piloto, 9 mensagens agrupadas referenciaram 184 fatos. | `IXBRL_EXIBICAO` |
| `EFM.5.02.05.14.hidden-fact-not-referenced` | O plugin EFM marca fatos em `ix:hidden` que não são referenciados por uma propriedade de estilo `-sec-ix-hidden`. Uma mensagem agrupada referenciou 6 fatos. | `IXBRL_EXIBICAO` |
| `EFM.6.05.42` | O plugin EFM marca conceito depreciado na versão da taxonomia. Duas mensagens identificaram dois conceitos e referenciaram 3 fatos cada; são 6 ocorrências de fato. | `TAXONOMIA_CONCEITO` |
| `DQC.US.0015.907` | Regra DQC de valores negativos: o fato `us-gaap:EffectiveIncomeTaxRateReconciliationAtFederalStatutoryIncomeTaxRate` foi sinalizado com `-0.21`. O alerta apareceu duas vezes no XML, mas ambas as entradas apontam para a mesma ocorrência; deduplicada, conta uma vez. A regra admite exceções dimensionais, portanto o contexto deve ser revisado. | `REGRA_SEMANTICA` |
| `xmlSchema:valueError` | O schema `cpmv-20251231.xsd`, linha 337, usa `xbrldt:hypercubeItem` sem import/include que declare esse namespace. É um erro de composição do schema, não um valor de fato fora do tipo. | `ESTRUTURA_SCHEMA` |

As categorias da última coluna são propostas para discussão, não rótulos
adjudicados. Para a primeira codificação, entregar a cada pessoa apenas o
[`Guia_Codificador_XBRL_v0.1.md`](./Guia_Codificador_XBRL_v0.1.md) e sua própria
planilha em branco. O crosswalk deste arquivo só deve ser usado na discussão
de divergências depois que as duas planilhas forem devolvidas.

## 4. Evidência e referências

- Implementação SEC EFM fixada no piloto:
  [fatos ocultos elegíveis](https://github.com/Arelle/EDGAR/blob/4891c4c9889c77af247428ceff4fa7cc52d534ea/validate/Filing.py#L3151),
  [fatos ocultos sem referência](https://github.com/Arelle/EDGAR/blob/4891c4c9889c77af247428ceff4fa7cc52d534ea/validate/Filing.py#L3194),
  [conceitos depreciados](https://github.com/Arelle/EDGAR/blob/4891c4c9889c77af247428ceff4fa7cc52d534ea/validate/Filing.py#L852)
  e [execução da regra DQC de valores negativos](https://github.com/Arelle/EDGAR/blob/4891c4c9889c77af247428ceff4fa7cc52d534ea/validate/Filing.py#L4054).
- Regra DQC:
  [DQC-US-0015 — Negative Values](https://github.com/DataQualityCommittee/dqc_us_rules/blob/ce280a5400c767a183ac66f6212854e39d43900e/docs/DQC_US_0015/DQC_0015.md)
  — explica que a maioria dos elementos deve ser positiva, as exceções
  dimensionais e a orientação sobre valores exibidos entre parênteses.
- Mapeamento de `.907` confirmado no arquivo de constantes SEC usado no piloto:
  `dqcrt-us-2025-constants.json` associa o QName acima ao ID `907`. Esse
  arquivo integra o commit do plugin SEC registrado no manifesto do piloto.

## 5. Procedimento entre codificadores

1. Cada codificador recebe o guia comum e uma cópia separada do CSV piloto; não recebe
   este crosswalk nem vê as respostas do outro.
2. Cada linha recebe uma categoria principal e uma justificativa curta,
   escrita com palavras próprias, mesmo quando a categoria parecer óbvia.
   Justificativas idênticas entre codificadores são tratadas como indício de
   reuso de respostas e invalidam a estimativa de concordância.
3. As cópias preenchidas são reunidas por `occurrence_id`; divergências são
   adjudicadas somente depois de calcular a concordância inicial.
4. Calcular kappa de Cohen e intervalo de confiança. Não reportar kappa antes de
   receber as duas codificações completas.
5. Usar estes 198 registros para calibração do piloto; a estimativa final de
   concordância deve ser obtida em amostra definida antes da análise principal.

## 6. Arquivos de trabalho

- `piloto_SEC/coding_pilot_coder_A.csv`
- `piloto_SEC/coding_pilot_coder_B.csv`

Os dois CSVs têm o mesmo conjunto de `occurrence_id`, ordem diferente e campos
`classification` e `rationale` vazios. O script os recria com:

```powershell
py -3.12 .\Executar_Piloto_SEC.py --export-coding-sheets
```
