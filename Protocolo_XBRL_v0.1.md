# Protocolo Experimental Preliminar

**Titulo de trabalho:** Empirical Characterization of SEC XBRL Validation Defects

**Autores sugeridos:**

1. Victor Cesar Santos de Melo
2. Prof. Dr. Fabio Gomes Rocha
3. Prof. Dr. Methanias Colaco Junior

Outros participantes somente apos confirmacao formal das contribuicoes.

## 1. Contexto

O estudo caracteriza defeitos residuais em instancias XBRL publicadas pela SEC. O objeto nao sao documentos contabeis ou empresas, mas artefatos XBRL submetidos a validacao automatizada.

O artigo base descreve barreiras qualitativas a adocao de XBRL no setor publico, mas nao caracteriza quantitativamente defeitos observaveis em instancias publicadas. Esta lacuna define a relevancia do estudo.

## 2. Objetivos e perguntas

**RQ1:** Quais classes de defeito de validacao sao observadas em instancias 10-K da SEC?

**RQ2:** Qual a prevalencia absoluta e relativa de cada classe?

**RQ3:** A classificacao dos defeitos apresenta concordancia substancial entre dois codificadores?

**RQ4:** O Arelle produz resultados deterministicos para uma mesma instancia e configuracao?

## 3. Hipoteses

**H1:** A classe Estrutural e a classe mais prevalente na amostra.

**H2:** A soma das prevalencias das classes Estrutural/Schema e Tipo/Formato supera a soma das demais classes.

**H3:** A classificacao entre dois codificadores alcanca kappa de Cohen >= 0,61.

**H4:** Duas execucoes consecutivas da mesma instancia produzem saidas equivalentes apos normalizacao.

H1 e H2 sao exploratorias e foram formuladas antes do piloto EFM. Como o piloto
revelou categorias não previstas, elas não devem ser testadas até a taxonomia
ser aprovada e congelada antes da coleta principal. H3 e H4 sao criterios de
validação do instrumento.

## 4. Objetos, unidades e populacao

- **Objeto:** instancia XBRL publicada.
- **Unidade de analise:** ocorrencia de defeito validavel.
- **Populacao:** formularios 10-K publicados pela SEC no periodo selecionado.
- **Amostra piloto:** 10 instancias para determinismo; os logs produziram 198
  ocorrencias referenciadas para calibracao inicial da classificacao.
- **Amostra principal:** 100 instancias 10-K selecionadas aleatoriamente de um trimestre fechado.
- **Escopo escolhido:** SEC 2026-Q1, N=100. O orientador concedeu liberdade
  para escolher o caminho metodologico; este plano operacional adota o
  trimestre e o tamanho de amostra ja propostos, sem aguardar nova resposta do
  orientador.

## 5. Variaveis

| Variavel | Tipo | Operacionalizacao |
|---|---|---|
| Classe | Nominal | Estrutural/Schema, Inline XBRL/Exibicao, Tipo/Formato, Calculo, Formula, Dimensional, Conceito/Versao de Taxonomia, Extensao, Regra Semantica, Consistencia, Nao Classificavel |
| Frequencia absoluta | Razao | Numero de ocorrencias da classe |
| Frequencia relativa | Razao | Ocorrencias da classe / total de ocorrencias classificadas |
| Kappa de Cohen | Continuo | Concordancia em subamostra independente |
| Determinismo | Binario | Saidas normalizadas iguais em duas execucoes |

O evento unitario sera uma ocorrencia de fato ou de schema referenciada no log.
Mensagens agrupadas serao desdobradas pelas referencias individuais. A chave de
deduplicacao sera `adsh + messageCode + conceito da regra + QName do fato +
arquivo + linha + fragmento + contexto + unidade`. Alertas repetidos com a
mesma chave serao contados uma vez. Para mensagens de schema sem referencia a
fato, a unidade sera o arquivo e a linha do erro. A contagem de mensagens do
log sera reportada separadamente da contagem de ocorrencias.

**Unidade de confiabilidade:** a classificacao e determinada pela regra que
gera a mensagem e, no piloto, cada `messageCode` recebeu uma unica categoria em
todas as suas ocorrencias. A concordancia entre codificadores sera, portanto,
estimada no nivel do `messageCode` (30 codigos na amostra principal), nao em
cada uma das 10.764 ocorrencias. Isso evita pseudo-replicacao: repetir a mesma
regra centenas de vezes inflaria o kappa sem acrescentar informacao sobre a
confiabilidade do instrumento. A categoria atribuida a cada codigo e depois
aplicada a todas as ocorrencias daquele codigo.

## 6. Taxonomia

1. **Estrutural/Schema:** estrutura XML/XSD, importacao de namespace, contexto, unidade ou referencia estrutural invalida.
2. **Inline XBRL/Exibicao:** posicao, visibilidade e referencia de fatos em `ix:hidden`.
3. **Tipo/Formato:** valor lexical incompatível com o tipo/formato declarado.
4. **Calculo:** violacao de relacao aritmetica entre fatos.
5. **Formula:** falha em formula, assertiva ou expressao formal.
6. **Dimensional:** dimensao, membro ou combinacao dimensional invalida.
7. **Conceito/Versao de Taxonomia:** conceito depreciado ou selecao de conceito/versao inadequada.
8. **Extensao:** definicao, relacionamento ou uso indevido de estruturas proprias do emissor, exceto erro puramente sintatico de schema.
9. **Regra Semantica:** regra DQC ou outra regra de negocio que avalia significado, sinal ou relacao esperada de fatos.
10. **Consistencia:** divergencia entre fatos, periodos, contextos ou representacoes relacionadas.
11. **Nao Classificavel:** evidencia insuficiente ou regra fora das categorias acima.

O `Codebook_Classificacao_XBRL_v0.1.md` e um crosswalk interno com
interpretacoes provisórias dos códigos observados; não deve ser compartilhado
antes da codificação independente. A aprovação do orientador foi reportada
pelo usuario, que informou ter liberdade para escolher o caminho metodologico.
A taxonomia sera congelada depois da calibracao entre codificadores. Os
codificadores recebem `Guia_Codificador_XBRL_v0.1.md`, que define as categorias
sem antecipar o crosswalk; nao e necessario aguardar nova resposta do orientador.

## 7. Instrumentacao

- **Validador:** Arelle na versao 2.45.3.
- **Conjunto de regras:** EFM da SEC, release v78 (26.3), no disclosure
  system `efm-blocking`.
- **Plugins necessários:** SEC Inline Transforms e Xule/DQCRT, além do plugin
  EFM. Os commits e diretórios efetivamente usados devem constar no manifesto.
- **Baseline:** `efm-blocking`.
- **Sensibilidade:** `efm` em subamostra definida antes da coleta.
- **Saida:** `--logFile` em XML.
- **Campos:** `messageCode`, `level`, `file`, `line`, `column`, `text`.
- **Ambiente:** Python 3.12.10 e Arelle 2.45.3 no piloto; sistema operacional,
  versões e commits dos plugins devem ser registrados para cada execução.
- **Integridade:** SHA-256 de todos os pacotes e instancias.
- **Reprodutibilidade:** script versionado, seed fixa e manifest de entrada.
- **Execucao da amostra principal:** `Executar_Piloto_SEC.py` recebe trimestre,
  tamanho, seed e diretório de saída; `--plan-only` confere a seleção antes da
  execução e `--download` busca dados e pacotes SEC ausentes com User-Agent
  identificado. `--resume-run` valida a identidade do manifesto, os artefatos
  concluídos e o ambiente antes de continuar uma execução interrompida; use
  `--overwrite-run` somente para reiniciar e substituir os logs anteriores.
  Requisições com falhas transitórias de rede, HTTP 429 ou 5xx recebem até três
  tentativas com espera progressiva. HTTP 403 não é repetido automaticamente:
  confirme o User-Agent e o acesso antes de retomar.
- **Comando planejado:** apos configurar `SEC_USER_AGENT`, executar primeiro
  com `--plan-only` para registrar e revisar a lista sorteada; em seguida
  remover `--plan-only` para baixar pacotes e validar.

  ```powershell
  py -3.12 Executar_Piloto_SEC.py --quarter 2026q1 --sample-size 100 --seed 20261220 --output-dir amostra_principal_SEC --download --plan-only
  py -3.12 Executar_Piloto_SEC.py --quarter 2026q1 --sample-size 100 --seed 20261220 --output-dir amostra_principal_SEC --download
  ```
- **Retomada:** se a execução parar após registrar filings concluídos, confirme
  primeiro que o acesso SEC funciona e então use:

  ```powershell
  py -3.12 Executar_Piloto_SEC.py --quarter 2026q1 --sample-size 100 --seed 20261220 --output-dir amostra_principal_SEC --download --resume-run
  ```
- **Status operacional em 26/11/2026:** a amostra planejada contém 100 filings
  entre 4.262 elegíveis. A coleta foi concluída em 100/100 filings; os 200 logs
  foram produzidos, todos os códigos de retorno foram zero e os plugins EFM,
  SEC Inline Transforms e Xule foram confirmados em todas as execuções.
  Noventa e nove pares foram determinísticos após a normalização revisada
  (99%, acima do limiar operacional de 90%). A normalização passou a ordenar
  também os membros de propriedades com valor de conjunto e as enumerações de
  conceitos dentro das mensagens, que variavam de ordem entre execuções sem
  alterar o resultado da validação. Permanece uma divergência (filing 87,
  MERIDIAN HOLDINGS INC./NV): a ordem das sentenças que listam membros
  dimensionais difere entre as duas execuções, com referências, códigos e
  severidade idênticos. Essa diferença residual foi relatada, não normalizada.
  Houve atividade DQCRT registrada em 194/200 execuções, sem registro em três
  filings. A etapa de calibração dos codificadores do piloto ainda está
  pendente. Como a coleta principal ocorreu antes dessa calibração, essa
  sequência é um desvio do procedimento planejado e será explicitada no artigo.
  As planilhas principais foram classificadas pelos dois codificadores: 28 dos
  30 tipos de mensagem coincidiram (93,33%), kappa de Cohen de 0,918 (IC 95%
  0,789–1,000) e duas divergências adjudicadas como `REGRA_SEMANTICA`. As
  categorias foram então aplicadas às 10.764 ocorrências, gerando
  `amostra_principal_SEC/resultados_amostra_principal.json`.- **Comparação de repetibilidade:** excluir entradas `info` e `debug`, ignorar
  campos `cid`, `time`, `duration`, `timestamp` e `elapsed`, normalizar caminhos,
  ordenar os membros de propriedades com valor de conjunto e as enumerações de
  conceitos dentro das mensagens, e manter mensagens `info-result`, `warning`,
  `error` e `critical`.

O exit code nao sera usado como resultado primario, pois a confirmacao sera feita por meio do log estruturado.

## 8. Delineamento

Estudo observacional transversal de caracterizacao com validação instrumental. Nao havera comparacao causal ou tratamento experimental.

A amostragem aleatoria simples sera baseada em uma lista completa das 10-K elegiveis do trimestre. Os pacotes indisponiveis, corrompidos ou fora do escopo serao registrados em um log de exclusao.

## 9. Procedimento piloto

1. Baixar o pacote SEC e registrar o manifest.
2. Executar uma amostra piloto de 10 instancias duas vezes.
3. Normalizar os logs e comparar o conjunto de mensagens.
4. Validar que os campos necessarios podem ser extraidos sem perdas.
5. Para o piloto 2026 Q2, classificar as 198 ocorrencias referenciadas extraidas
   dos logs da primeira execucao. O manifesto registra a distribuicao por codigo.
6. Dois codificadores recebem o guia comum e classificam independentemente os
   CSVs separados; não compartilhar entre eles as respostas nem o crosswalk
   provisório antes de concluir ambas as planilhas.
7. Calcular kappa de Cohen e intervalo de confianca somente depois de receber
   as duas codificacoes independentes no nivel do `messageCode`.
8. Se kappa < 0,41, revisar o codebook e repetir a calibracao; se estiver entre
   0,41 e 0,60, exigir nova calibracao.
9. **Verificacao de independencia:** as planilhas piloto devolvidas em
   27/11/2026 continham as mesmas categorias e os mesmos textos de
   justificativa nas 198 linhas, o que indica reuso de respostas. O kappa
   observado de 1,00 nao pode ser reportado como concordancia entre
   codificadores independentes. As duas planilhas devem ser refeitas por
   pessoas distintas, sem acesso as respostas uma da outra, e a divergencia de
   justificativas deve ser conferida antes de aceitar o resultado.
9. O kappa do piloto serve para calibracao. A confiabilidade final deve ser
   estimada em uma amostra definida da coleta principal, pois o piloto tem
   apenas 10 filings e forte desequilibrio entre codigos.
10. Somente apos congelar taxonomia, regras de deduplicacao e amostra principal
    iniciar a coleta de producao.

O determinismo deve manter pelo menos 90% dos logs normalizados equivalentes em repeticoes. Qualquer falha sera documentada antes de nova coleta.

**Resultado instrumental do piloto 2026 Q2:** a configuração EFM foi executada
com sucesso nas 10 submissões, duas vezes cada. EFM, SEC Inline Transforms,
Xule e atividade DQCRT foram confirmados em 20/20 execuções. Após normalizar
campos operacionais, os 10 pares de logs foram equivalentes. O detalhamento e
os hashes estão em `Relatorio_Piloto_SEC_2026Q2.md` e
`piloto_SEC/manifest.json`. Este resultado valida a execução e a repetibilidade
no piloto; não substitui a calibração da taxonomia nem o cálculo do kappa entre
codificadores.

## 10. Plano estatistico

- Percentuais serao acompanhados por intervalo de confiança exato ou bootstrap.
- A frequencia por classe sera calculada por ocorrencia; prevalencia por
  submissao sera reportada separadamente como filings com ao menos uma
  ocorrencia da classe.
- O kappa tera intervalo de confiança nominal de 95%.
- H1 sera avaliada pela ordem das estimativas e intervalos de confiança.
- H2 sera avaliada pela diferenca entre a soma das prevalencias
  Estrutural/Schema + Tipo/Formato e a soma das demais classes.
- A dependencia entre defeitos da mesma instancia sera considerada por bootstrap agrupado por instancia.
- Sensibilidade: recalcular os resultados no nivel `efm` em subamostra ou amostra completa.

## 11. Ameaças à validade

| Tipo | Ameaca | Mitigacao |
|---|---|---|
| Construção | O validador nao mede qualidade contabil | Definir defeito como falha de validacao |
| Construção | Taxonomia não representa todas as mensagens | Calibracao e categoria nao classificavel |
| Interna | Logou exclusao seletiva | Registrar todas as exclusoes |
| Interna | Erros dependentes na mesma instancia | Bootstrap agrupado |
| Externa | Apenas SEC e 10-K | Declarar limite do escopo |
| Conclusao | Taxonomia discordante | κ >= 0,61 |
| Conclusao | Nao determinismo | Nao prosseguir sem verificacao |

## 12. Entregaveis

- Script de coleta e execucao.
- Manifest e hashes.
- Logs brutos.
- Logs normalizados.
- Subamostra anotada por dois codificadores.
- Resultados tabulares.
- Artigo e dados anonimizados de acordo com licenca adequada.
