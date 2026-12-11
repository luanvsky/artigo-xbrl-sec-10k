# Correções prontas do artigo XBRL — §3.4, manual da SEC e piloto Q2 × Q1

Preparado em 09/12/2026, a partir do texto local
`~/workspace/artigos/artigo-xbrl-pt-BR.md` (1.057 linhas).
Nada aqui foi aplicado ao artigo: são textos prontos para colar, para
Victor revisar com o Prof. Fábio antes da submissão de 20/12/2026.

## 1. URL do manual da SEC — VERIFICADA em 09/12/2026

A nota interna no fim do artigo dizia que o PDF do EDGAR Filer Manual
não pôde ser verificado em 27/11/2026 por bloqueio automatizado do site
da SEC. Verificação feita hoje:

- Página-índice da SEC, https://www.sec.gov/edgar/filermanual, lista
  "9/14/2026 — Volume II: EDGAR Filing (Version 78) (PDF)".
- PDF final da Versão 78, aberto e conferido em 09/12/2026:
  **https://www.sec.gov/files/edgar/filermanual/edgarfm-vol2-v78.pdf**
  — cabeçalho "September 14, 2026 VERSION 78", Release 26.3 / EFM v78,
  o que confirma a versão citada no artigo e o commit `4891c4c`
  (`edgar26.3`) do plugin Arelle-EDGAR registrado no manifesto.
- Atenção, sem efeito sobre o estudo: a mesma página-índice já lista
  uma Versão 79, de 12/7/2026. Ela **não** deve substituir a citação,
  porque a validação do estudo usou a v78. Se um revisor perguntar,
  a resposta é: validação com EFM v78 (Release 26.3); a v79 é posterior
  à coleta e não altera os resultados.

### Texto pronto para a referência (substituir as linhas 1034–1035)

> U.S. SECURITIES AND EXCHANGE COMMISSION. **EDGAR Filer Manual,
> Volume II: EDGAR filing**, Release 26.3 (EFM v78). Washington, DC:
> SEC, 2026. Disponível em:
> https://www.sec.gov/files/edgar/filermanual/edgarfm-vol2-v78.pdf.
> Acesso em: 9 dez. 2026.

## 2. §3.4, passo 3 — as 11 classes (substitui os 6 rótulos antigos)

Problema: o passo 3 da §3.4 (linhas 461–462) lista 6 rótulos —
Estrutural/Esquema, Tipo/Formato, Semântica/Valor,
Relacional/Referencial, Apresentação, Outro — mas o estudo usa a
taxonomia de 11 classes que aparece no resumo ("taxonomia de onze
classes"), na §4.3 ("o mesmo guia, com as onze categorias") e no
Quadro 4.4. O Quadro 4.3 mostra 8 rótulos efetivamente usados pelos
codificadores nos 30 tipos de mensagem; as 3 restantes — FORMULA,
EXTENSAO e NAO_CLASSIFICAVEL — estavam no codebook e tiveram
0 ocorrências (Quadro 4.4). 8 + 3 = 11, portanto não há divergência
nos números — só na descrição da §3.4.

### Texto pronto para colar no passo 3 da §3.4

> 3. **Classificação por classe de defeito:** cada ocorrência foi
> classificada em uma das onze classes do codebook —
> `ESTRUTURA_SCHEMA`, `DIMENSIONAL`, `TAXONOMIA_CONCEITO`,
> `IXBRL_EXIBICAO`, `CALCULO`, `REGRA_SEMANTICA`, `CONSISTENCIA`,
> `TIPO_FORMATO`, `FORMULA`, `EXTENSAO` e `NAO_CLASSIFICAVEL` —
> usando o Guia do Codificador (`Guia_Codificador_XBRL_v0.1.md`) e o
> Codebook de Classificação (`Codebook_Classificacao_XBRL_v0.1.md`).
> Três classes (`FORMULA`, `EXTENSAO`, `NAO_CLASSIFICAVEL`) não
> tiveram ocorrências na amostra principal (Quadro 4.4).

### Coerência com o resto do texto

- H1 e H2 (Quadro 3.1) usam "Estrutural/Esquema" e "Tipo/Formato":
  são os nomes em prosa de `ESTRUTURA_SCHEMA` e `TIPO_FORMATO`.
  Não é preciso renomeá-las, mas vale acrescentar os códigos entre
  parênteses no Quadro 3.1 para fechar a correspondência:
  H1 — `ESTRUTURA_SCHEMA` é a classe mais prevalente;
  H2 — a soma de `ESTRUTURA_SCHEMA` e `TIPO_FORMATO` supera a soma
  das demais classes.
- Não foi inventado nenhum mapeamento 1:1 entre os 6 rótulos antigos
  e as 11 classes: os rótulos antigos não correspondem à taxonomia
  usada, e é por isso que o passo 3 deve ser substituído, não remendado.

## 3. Piloto do 2º trimestre × amostra do 1º — parágrafo pronto

O texto já sustenta a explicação: a §3.2.4 define o piloto como
instrumental (validar protocolo, configuração, extração e codebook),
a §5.5 diz que o piloto "é uma verificação de medição e
repetibilidade, não um teste de H1 ou H2", e a configuração
(Arelle 2.45.3, `efm-blocking`, EFM v78, seed `20261220`) foi mantida
idêntica entre piloto e amostra principal. O que falta é dizer isso
explicitamente no ponto em que o leitor nota a diferença de trimestres.

### Texto pronto para inserir ao fim da §3.2.4 (depois de "Nenhum ajuste no protocolo foi necessário após o piloto…")

> O piloto utilizou um conjunto independente de 10 submissões do
> segundo trimestre de 2026 (570 registros elegíveis), e não uma
> subamostra da amostra principal do primeiro trimestre de 2026
> (4.262 elegíveis). Por ser instrumental — calibrar o protocolo e o
> codebook antes do estudo principal, com a mesma configuração de
> validação e a mesma seed —, a diferença de trimestre não afeta as
> estimativas da amostra principal, e os resultados do piloto não
> foram agregados aos do estudo principal.

### Versão curta, para a §4.1, se preferir só uma frase lá

> O piloto é um conjunto independente de calibração do segundo
> trimestre de 2026; seus resultados não foram agregados à amostra
> principal do primeiro trimestre.

### Uma pergunta em aberto (não inventar a resposta)

O texto não registra **por que** o piloto usou o 2º trimestre. Se
houve um motivo prático (por exemplo, disponibilidade dos dados
quando o piloto foi executado), vale acrescentar uma oração com esse
motivo — confirmar com o orientador antes de submeter. Sem ele, o
parágrafo acima já resolve a objeção metodológica.

## 4. Financiamento e nota interna — resolução

- **Apagar o bloco inteiro da "Nota ao autor"** (linhas 1049–1057,
  do "**Nota ao autor:**" até "O campo de financiamento precisa ser
  preenchido."). Ele é o único lugar que pede para preencher o
  financiamento e confirmar a URL — os dois pontos já resolvidos
  acima.
- **Manter a declaração que já existe** na seção Declarações:
  "Financiamento: Não houve financiamento externo para este estudo."
  Não há campo a preencher; a nota é que estava desatualizada.

## 5. O que ainda falta (fora deste documento)

- Aplicar as mesmas correções à **versão em inglês** do artigo — a
  cópia local disponível aqui é só a pt-BR; a versão en não estava
  em `~/workspace/artigos/`.
- Decisão do orientador: confirmar o motivo do piloto Q2 (item 3) e
  o acréscimo dos códigos em H1/H2 (item 2).
- As pendências do artigo de Cloud (Tabelas III–V preliminares,
  afiliações, nome completo de Alisson, referências) continuam
  bloqueadas em Alisson e Erik e não entram neste documento — ver o
  checklist em `checklist-submissao-e-mensagem-orientador.md`.
