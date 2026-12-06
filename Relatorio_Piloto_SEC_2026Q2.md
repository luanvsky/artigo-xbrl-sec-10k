# Relatório do piloto EFM da SEC — 2026 Q2

## Objetivo

Verificar se a configuração planejada consegue validar um filing 10-K completo
com EFM da SEC, SEC Inline Transforms e regras Xule/DQCRT, e se duas execuções
da mesma submissão produzem os mesmos resultados substantivos.

Este é um piloto instrumental. Os resultados abaixo não são estimativas da
amostra principal nem devem ser interpretados como prevalência de defeitos em
todos os 10-K da SEC.

## Método executado

- **População do trimestre:** 570 submissões 10-K elegíveis no dataset SEC
  Financial Statement Data Set 2026 Q2.
- **Amostra:** 10 submissões sorteadas com seed `20261220`.
- **Entrada do validador:** pacote XBRL ZIP completo de cada submissão, não o
  XML tabular extraído.
- **Validador:** Arelle 2.45.3, Python 3.12.10, Windows 64-bit.
- **Configuração:** `efm-blocking`, plugin EFM da SEC, SEC Inline Transforms e
  Xule/DQCRT.
- **Versões registradas:** EFM 1.26.3, SEC Inline Transforms 19.2 e Xule
  3.0.30057.
- **Integridade:** SHA-256 de cada ZIP registrado no manifesto.
- **Repetição:** duas execuções independentes por submissão, totalizando 20
  execuções.

As duas execuções de cada submissão terminaram com código de retorno 0. Em
todas as 20, o log confirmou a ativação dos três plugins e registrou atividade
DQCRT. O código de retorno não foi usado como substituto da leitura do log: por
exemplo, uma submissão apresentou uma mensagem `xmlSchema:valueError` apesar
do retorno 0.

## Resultados do piloto

| Medida | Resultado |
|---|---:|
| Submissões 10-K elegíveis no quadro amostral | 570 |
| Submissões validadas | 10 |
| Execuções completas | 20 de 20 |
| Execuções com EFM, SEC transforms e Xule ativados | 20 de 20 |
| Execuções com atividade DQCRT registrada | 20 de 20 |
| Submissões com logs equivalentes após normalização | 10 de 10 (100%) |
| Entradas warning/error no log da primeira execução | 15 (14 warnings e 1 error) |
| Ocorrências individuais após desdobrar referências e deduplicar | 198 |
| Submissões com ao menos uma entrada warning/error | 9 de 10 |

As 15 entradas warning/error do XML são alertas do validador, alguns agrupando
vários fatos. Para a análise por ocorrência, cada referência individual do log
foi extraída; alertas duplicados para o mesmo fato/local foram deduplicados.
Assim, duas entradas idênticas de DQC geraram uma ocorrência, e cada alerta
agrupado de fato oculto ou conceito depreciado foi desdobrado em seus fatos.

| Código no log | Entradas no XML | Ocorrências individuais |
|---|---:|---:|
| `EFM.5.02.05.14.hidden-fact-eligible-for-transform` | 9 | 184 |
| `EFM.5.02.05.14.hidden-fact-not-referenced` | 1 | 6 |
| `EFM.6.05.42` | 2 | 6 |
| `DQC.US.0015.907` | 2 | 1 |
| `xmlSchema:valueError` | 1 | 1 |
| **Total** | **15** | **198** |

O mapeamento provisório está em
[`Codebook_Classificacao_XBRL_v0.1.md`](./Codebook_Classificacao_XBRL_v0.1.md).
Para a codificação independente, use o
[`Guia_Codificador_XBRL_v0.1.md`](./Guia_Codificador_XBRL_v0.1.md) e entregue
uma planilha separada a cada codificador; não compartilhe o crosswalk antes de
ambos devolverem suas respostas. As categorias ainda não foram atribuídas por
codificadores independentes; 198 é a quantidade de observações a classificar,
não a quantidade de defeitos confirmados.

Os códigos e ocorrências foram:

Esses resultados não confirmam causas-raiz nem prevalência na população. Uma
mensagem warning não deve ser descrita automaticamente como erro material do
relatório; a categoria final depende do codebook e da revisão dos codificadores.

## Reprodutibilidade e normalização

Os logs brutos diferem por informações operacionais. A comparação excluiu
entradas `info` e `debug`, ignorou campos `cid`, `time`, `duration`, `timestamp`
e `elapsed`, e normalizou caminhos de arquivos. Os demais campos das mensagens
foram preservados; mensagens `info-result` e mensagens de warning/error foram
mantidas. Após essa normalização, os dez pares tiveram o mesmo conjunto de
entradas.

Na primeira comparação, mensagens `debug` com tempos de carregamento de
taxonomias e um identificador temporário `cid` impediram uma equivalência
artificial. A regra de normalização foi corrigida, aplicada novamente aos 20
logs já produzidos e documentada no script. Não foi necessário repetir as
validações para essa correção, pois os arquivos brutos foram preservados.

## Arquivos e reprodução

- Manifesto, hashes, códigos de retorno e resultados por submissão:
  `piloto_SEC/manifest.json`.
- Logs XML brutos: `piloto_SEC/efm_runs/`.
- Observações e duas planilhas independentes em branco:
  `piloto_SEC/coding_pilot_coder_A.csv` e
  `piloto_SEC/coding_pilot_coder_B.csv`.
- Pacotes XBRL ZIP usados: subpastas numeradas em `piloto_SEC/`.
- Script: `Executar_Piloto_SEC.py`.
- Codebook provisório: `Codebook_Classificacao_XBRL_v0.1.md`.
- Guia a entregar aos codificadores: `Guia_Codificador_XBRL_v0.1.md`.

Com Arelle 2.45.3, plugins nos commits registrados no manifesto e os pacotes
locais presentes, execute:

```powershell
py -3.12 .\Executar_Piloto_SEC.py
```

Para recalcular somente as comparações normalizadas a partir dos logs já
gerados:

```powershell
py -3.12 .\Executar_Piloto_SEC.py --recanonicalize
```

Para recriar as duas planilhas de codificação independentes a partir dos logs:

```powershell
py -3.12 .\Executar_Piloto_SEC.py --export-coding-sheets
```

## Limitações e próxima etapa

1. A amostra de 10 serve apenas para testar a instrumentação; é pequena para
   estimar prevalências.
2. O crosswalk contém mapeamentos provisórios; falta aprovação do orientador e
   classificação independente dos 198 registros. Para preservar a
   independência, os codificadores recebem o guia sem o crosswalk.
3. O kappa ainda não foi calculado. As duas planilhas estão vazias de propósito
   e devem ser preenchidas separadamente antes de comparar respostas.
4. A amostra concentra 184/198 observações em um código de fatos ocultos; esse
   piloto serve para calibração, não para estimar a concordância final.
5. Antes da coleta principal, confirmar o trimestre/amostra principal e
   congelar as hipóteses, categorias e regras de inclusão, exclusão e
   deduplicação.
6. Os commits dos plugins estão registrados, mas os diretórios dos clones ficam
   em `%TEMP%`. Para reproduzir em outra máquina, será necessário obter esses
   mesmos commits e configurar os caminhos dos plugins.
