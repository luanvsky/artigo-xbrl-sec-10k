# Plano de execucao integral — prazo interno 20/12/2026

**Status em 26/11/2026.** O orientador deixou a decisao metodologica a criterio
do pesquisador; nao aguardaremos nova aprovacao. Plano operacional: amostra
principal SEC 2026-Q1, N=100, conforme o protocolo. A entrega ao professor em
20/12 e separada da submissao externa a um congresso ou seminario.

## 3. Situação em 27/11/2026 — concluído

- Piloto EFM em 10 filings (2026-Q2), 20 execuções, plugins confirmados em 20/20.
- Amostra principal 2026-Q1 coletada: 100/100 filings, 200 logs, exit code zero
  em todas, plugins ativos em todas, DQCRT registrado em 194/200.
- Determinismo: 99/100 pares equivalentes após normalização revisada.
- 4.547 entradas warning/error expandidas e deduplicadas em **10.764
  ocorrências**, cobrindo **30 tipos de mensagem** em 96 filings.
- Codificação independente concluída: 28/30 códigos coincidentes,
  **kappa = 0,918** (IC 95% 0,789–1,000), zero justificativas idênticas.
- Duas divergências adjudicadas como `REGRA_SEMANTICA`.
- Artigo escrito: resumo, introdução, revisão de literatura, método, resultados,
  discussão, ameaças, reprodutibilidade, conclusão e referências (18 entradas).
- Pipeline e análise cobertos por **23 testes automatizados**.

## 26/11 a 02/12 — obter dados e iniciar codificacao (CONCLUÍDO)

- ~~Obter o dataset SEC 2026-Q1 e gerar o quadro elegivel de 10-K.~~ Feito:
  4.262 elegíveis.
- ~~Sortear 100 filings e registrar seed, exclusoes, accessions e hashes.~~ Feito:
  seed `20261220`, nenhuma exclusão.
- ~~Obter pacotes XBRL completos para os 100 filings.~~ Feito, com SHA-256.
- ~~Usar um SEC User-Agent com contato real do pesquisador.~~ Feito.
- ~~Designar dois codificadores humanos e distribuir guia neutro e planilhas
  A/B separadamente.~~ Feito na amostra principal.

## 03/12 a 09/12 — calibrar e executar (CONCLUÍDO)

- ~~Receber as duas codificacoes independentes e calcular kappa.~~ Feito:
  0,918.
- ~~Resolver divergencias e congelar taxonomia e regras de deduplicacao.~~ Feito.
- ~~Executar os 100 filings em `efm-blocking`; guardar logs, hashes e exclusoes.~~
  Feito.
- **Pendência:** subamostra de sensibilidade `efm` não foi executada. Decidir se
  entra como limitação declarada ou se será executada.

## 10/12 a 15/12 — analisar (CONCLUÍDO)

- ~~Consolidar ocorrencias por filing e classe; calcular frequencias e
  prevalencias.~~ Feito, com bootstrap agrupado por filing.
- ~~Calcular intervalos de confianca agrupados por filing.~~ Feito.
- ~~Executar a classificacao independente e estimar concordancia.~~ Feito.
- ~~Avaliar H1/H2 e reportar limites e desvios do protocolo.~~ Feito.

## 16/12 a 20/12 — redigir e entregar

- ~~Completar Results, Discussion, Limitations, referencias e declaracoes.~~ Feito.
- ~~Definir destino externo conforme `Estrategia_Submissao_Externa.md`.~~ Feito:
  Rota B (evento de computação) é o foco; RITA é a alternativa secundária.
- Revisar autoria e contribuicoes com os coautores.
- Formatar no template do veículo escolhido.
- Entregar PDF e pacote de reprodutibilidade ao professor ate 20/12.

## Submissao externa

Ver `Estrategia_Submissao_Externa.md`. Resumo:

- **Foco principal: Rota B (evento de computação)** — produzir versão curta de
  6–8 páginas e mirar workshop ou evento regional; confirmar prazo na chamada
  oficial. Candidatos: CBSoft (trilhas SBCARS, SAST, workshops satélites),
  ERES, SBSI, ANPCONT, congressos estaduais de contabilidade e workshops
  satélites internacionais.
- **Rota A (periódico, alternativa secundária, sem data fixa):** RITA (UFRGS)
  está aceitando submissões e é a alternativa verificada.
- **JACSM descartado para agora:** publicação suspensa desde 1º/03/2024; não
  submeter ao JACSM sem confirmação de reabertura; não submeter em dois veículos
  ao mesmo tempo.

## Dependencias que exigem acao

- Confirmar chamadas abertas para 2027 nas frentes de ES empírica, SI e
  contabilidade.
- Decidir sobre a subamostra de sensibilidade `efm`.
- Definir destino externo específico (evento de computação) e formatar o artigo
  no template do evento escolhido.
