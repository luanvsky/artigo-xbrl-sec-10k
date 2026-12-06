# Apresentação — 5 minutos

**Disciplina:** Engenharia de Software Experimental (PROCC0094) · Prof. Methanias
**Aluno:** Victor Cesar Santos de Melo · **Orientador:** Fábio Gomes Rocha
**Tema:** Mineração de defeitos em relatórios XBRL

> **Slides prontos:** `Slides_XBRL_5min.pdf` — 9 slides (título + 8 de conteúdo), na mesma ordem deste roteiro. Cada slide tem **uma âncora** e poucas linhas de apoio: é para olhar e lembrar, não para ler.
> **Cronometragem verificada:** 596 palavras de narração = **4 min 35 s** em ritmo normal (130 palavras/min). Sobram ~25 s de respiro — proposital, para as pausas.

> **Regra de ouro deste roteiro: 9 slides — 1 de título + 8 de conteúdo.** Se você decorar só a **palavra-âncora** de cada slide (a linha em negrito), a frase vem atrás. **Não decore o texto inteiro** — decore as 9 âncoras e improvise o resto.

---

## As 9 âncoras (decore SÓ isto)

| # | Âncora | Tempo |
|---|---|---|
| 1 | **XBRL é software. Defeito de XBRL é defeito de software.** | 0:00 |
| 2 | **O problema: erro de validação é frequente.** | 0:25 |
| 3 | **A pergunta: medir defeito é estável e comparável entre jurisdições?** | 0:50 |
| 4 | **Objetivo: caracterizar. Depois, comparar.** | 1:20 |
| 5 | **O instrumento: o Arelle.** | 1:50 |
| 6 | **O que eu meço: classe de defeito, por fato.** | 2:40 |
| 7 | **Como eu valido: o instrumento primeiro.** | 3:20 |
| 8 | **O que me derruba: só vejo o que passou.** | 4:10 |
| 9 | **Um escopo que fecha.** | 4:35 |

---

## Slide 1 — Título

**Na tela:**
> **Mineração de defeitos em relatórios XBRL**
> Uma análise empírica em diferentes jurisdições
> Victor Cesar Santos de Melo · Orientador: Fábio Gomes Rocha
> Engenharia de Software Experimental — 2026.2

**Narração (0:00–0:25):**
> "Boa tarde. Meu nome é Victor Melo, orientado pelo professor Fábio Rocha.
> Meu tema é defeitos em relatórios XBRL.
> E a minha tese começa com uma troca de olhar: **XBRL é software. Defeito de XBRL é defeito de software.**"

*↳ Olhe para a plateia nesta última frase. É a única frase que importa no slide 1.*

---

## Slide 2 — O problema
**Na tela:**
> **XBRL** = padrão global de relatório financeiro legível por máquina
> Governos, reguladores e empresas publicam assim
> **Mas:** erros de validação são frequentes
> → afetam qualidade, comparabilidade e transparência
> *Bases públicas: SEC (EUA) · ESMA (UE) · Companies House (Reino Unido)*

**Narração (0:25–0:50):**
> "XBRL é o padrão global de relatório financeiro legível por máquina.
> Governos, reguladores e empresas publicam nesse formato.
> Só que erros de validação são frequentes — e atingem a qualidade e a comparabilidade do dado.
> E o dado é público: SEC, ESMA, Companies House."

---

## Slide 3 — A pergunta

**Na tela:**
> **É possível medir defeito de validação XBRL de forma...**
> ✅ **estável?**
> ✅ **classificável?**
> ✅ **reprodutível?**
> **...e o perfil de defeito varia entre jurisdições?**

**Narração (0:50–1:20):**
> "A minha pergunta é: é possível medir defeito de validação de forma estável, classificável e reprodutível?
> E, uma vez medido: o perfil de defeito varia entre jurisdições?
> Repare que eu pergunto primeiro se **dá para medir**. Só depois pergunto o que a medição mostra."

*↳ Se travar, pule a última frase e vá para o slide 4.*

---

## Slide 4 — Objeto e finalidade

**Na tela:**
> **OBJETO:** o artefato de software — a instância XBRL
> **FINALIDADE:** **caracterizar** (primazia) → depois comparar
> **PERSPECTIVA:** Engenharia de Software Experimental
> **AMBIENTE:** bases públicas, medição local
> ❌ não avalio a empresa · ❌ não avalio o número contábil

**Narração (1:20–1:50):**
> "O meu objeto é o artefato: a instância XBRL.
> A finalidade é **caracterizar** — descrever e classificar.
> Comparar entre jurisdições vem depois, e é secundário.
> A perspectiva é Engenharia de Software Experimental.
> E o que eu **não** faço: não avalio a empresa, nem se o número contábil está certo. Eu avalio conformidade com a especificação."

---

## Slide 5 — O instrumento (o slide mais forte)

**Na tela:**
> **Arelle** — processador XBRL certificado pela XBRL International
> Já traz os conjuntos de regras de cada jurisdição
> **SEC** `efm` · **UE** `esef` · **Reino Unido** `hmrc`
> ✔ mesma ferramenta mede todas
> ✔ não dependo do regulador publicar nada
> ✔ qualquer um reproduz

**Narração (1:50–2:40):**
> "Aqui está o ponto mais importante do trabalho.
> Eu mediria os defeitos usando o Arelle — um processador XBRL de código aberto, **certificado pela XBRL International**.
> E ele já traz, no próprio pacote, os conjuntos de regras de cada jurisdição: o EFM americano, o ESEF europeu, o HMRC britânico.
> Isso significa três coisas. Primeiro: **a mesma ferramenta mede todas as jurisdições** — a diferença que eu encontrar não é diferença de ferramenta.
> Segundo: **eu não dependo de o regulador publicar relatório de validação.** Eu baixo a instância pública e valido localmente.
> Terceiro: **qualquer pessoa reproduz o meu resultado.**"

*↳ Este é o slide que ganha a apresentação. Fale devagar. Marque os três "primeiro / segundo / terceiro" com os dedos.*

---

## Slide 6 — O que eu meço

**Na tela:**
> **Taxonomia de defeito — duas dimensões**
> **A · Classe** (o que a regra verifica): estrutural, tipo, cálculo, fórmula, dimensional, extensão
> **B · Causa-raiz** (por que falhou): mapeamento, dado ausente, extensão indevida...
> ⚠️ **Causa-raiz NÃO é observável na saída do validador**
> **Medida principal:** defeitos **por fato** (não por arquivo)

**Narração (2:40–3:20):**
> "O que eu meço é a classe do defeito: estrutural, tipo de dado, cálculo, fórmula, dimensional, extensão.
> Eu também queria medir causa-raiz. **Mas causa-raiz não é observável na saída do validador.**
> O validador diz **que** regra falhou. Ele não diz **por quê**. Então causa-raiz exige julgamento humano, e fica para uma subamostra anotada.
> E a medida principal é defeito **por fato** — não por arquivo. Porque relatório grande tem mais defeito só por ser grande. Normalizar por tamanho é o que torna os arquivos comparáveis."

---

## Slide 7 — Como eu valido

**Na tela:**
> **1. Determinismo** — rodar 2× e comparar
> **2. Concordância** — 2 codificadores, **κ de Cohen**
> **3. Triangulação** — mesma taxonomia, várias jurisdições
> **4. Reprodutibilidade** — scripts e versões públicos
> **Piloto:** 6 fases, **critério de decisão declarado antes**

**Narração (3:20–4:10):**
> "Como eu valido? Quatro frentes, nesta ordem.
> Primeiro, **determinismo**: rodo a mesma instância duas vezes e comparo. Se não for estável, nada depois é interpretável.
> Segundo, **concordância**: dois codificadores classificam a mesma subamostra, e eu reporto o kappa de Cohen. Sem isso, a taxonomia é a minha opinião, e não um instrumento.
> Terceiro, **triangulação**: mesma taxonomia, mesma ferramenta, jurisdições diferentes.
> Quarto, **reprodutibilidade**: scripts, versões e critérios publicados.
> E o piloto tem seis fases, cada uma com o critério de decisão **declarado antes** de eu ver os dados."

---

## Slide 8 — Ameaças (não corte este slide)

**Na tela:**
> ⚠️ **Eu só vejo o que passou pelo filtro.**
> Instância publicada **já foi aceita** pelo regulador
> → meço **conformidade residual**, não "qualidade dos relatórios"
> ⚠️ **Jurisdição ≠ qualidade** — conjuntos de regras diferentes
> Estudo **observacional**, não experimento controlado

**Narração (4:10–4:35):**
> "Duas ameaças que eu quero declarar eu mesmo.
> A primeira: **eu só vejo o que passou pelo filtro.** Uma instância publicada já foi aceita pelo regulador. Então eu não meço a qualidade dos relatórios — eu meço a **conformidade residual**, o que sobrevive à validação.
> A segunda: **jurisdição não é qualidade.** Cada regulador tem um conjunto de regras diferente. Comparar direto seria comparar os instrumentos, não os relatórios.
> E uma honestidade: isto é um estudo **observacional**. Não é experimento controlado."

---

## Slide 9 — Escopo e fim

**Na tela:**
> **NO ARTIGO:** 1 pergunta · SEC · 1 trimestre · classe de defeito
> **TRABALHO FUTURO:** outras jurisdições · série histórica · causa-raiz · classificador
> **Uma pergunta bem respondida vale mais que quatro mal respondidas.**
> Obrigado.

**Narração (4:35–5:00):**
> "Para fechar: o artigo responde **uma** pergunta — classe de defeito, na SEC, em um trimestre.
> Outras jurisdições, série histórica, causa-raiz e classificador ficam como trabalho futuro.
> Porque **uma pergunta bem respondida vale mais que quatro mal respondidas.**
> E o piloto foi desenhado para que um resultado negativo seja informativo: se a taxonomia não sobreviver ao teste de concordância, **isso é o achado**.
> Obrigado."

---

# Estratégia para decorar (feita para TDAH)

### 1. Não decore o texto. Decore 9 âncoras e uma estrutura.

Seu cérebro guarda **estrutura**, não prosa. A estrutura é:

> **O QUE É (1-2) → PERGUNTA (3) → COMO (4-5-6-7) → LIMITE (8) → FIM (9)**

Isso são **5 blocos**. Se você lembrar os 5 blocos, você reconstrói os 9 slides.

### 2. A regra dos 3

Só **três** slides têm estrutura de lista. Decore os números, não as frases:

| Slide | Decore |
|---|---|
| 5 | **três** ganhos: mesma ferramenta · não dependo do regulador · reproduzível |
| 6 | **duas** dimensões: classe · causa-raiz (não observável) |
| 7 | **quatro** frentes de validação |

### 3. Uma frase = uma respiração

Cada frase do roteiro foi escrita para caber em **uma respiração**. Se você ficar sem ar, a frase está longa — corte na vírgula. **Pausa depois de cada ponto final.** A pausa parece longa para você e normal para a plateia.

### 4. Ensaio em 3 camadas (não ensaie do mesmo jeito 10 vezes)

| Camada | O que fazer | Quando |
|---|---|---|
| **1. Só âncoras** | Fale só as 9 âncoras em voz alta, em ordem. ~60 segundos. | 5× no dia anterior |
| **2. Slide a slide** | Grave um áudio por slide no celular. Ouça na fila, no ônus. | 2× |
| **3. Cronometrado** | Só 2 ensaios completos com cronômetro. Mais que 2 cansa e piora. | véspera e dia |

**Não ensaie mais de 3 vezes completo.** Ensaio excessivo gera vigilância e ansiedade — e a ansiedade é o que apaga a memória de trabalho.

### 5. Plano B se der branco

**Não tente lembrar a frase. Olhe para a tela e leia a âncora.** A âncora é o que destrava.

Se travar por mais de 3 segundos, use esta frase-ponte — ela funciona em qualquer slide:

> *"Deixa eu voltar um passo."*

E vá para a âncora do slide. A plateia não percebe. Funciona sempre.

### 6. Versão de emergência de 1 minuto (decore esta também)

Se o tempo apertar ou você travar geral, diga só isto:

> "XBRL é software; defeito de XBRL é defeito de software.
> Eu meço esses defeitos com o Arelle — ferramenta certificada, que já traz as regras da SEC, da UE e do Reino Unido. Então eu não dependo do regulador e qualquer um reproduz.
> A finalidade é caracterizar: que classe de defeito existe e com que frequência.
> A principal ameaça é que eu só vejo o que passou pelo filtro do regulador.
> E o piloto tem critérios de decisão declarados antes — se a taxonomia não passar no teste de concordância, isso é o achado. Obrigado."

Isso é **~95 palavras, 45 segundos** — e contém todo o essencial. **Se você decorar uma coisa só, decore isto.**

### 7. Antes de começar

- Beba água. **Não tome café imediatamente antes** — piora a ansiedade e o tremor.
- Tenha o slide 1 na tela 30 segundos antes. Olhe para a âncora.
- **Primeira frase é sempre a mesma:** "Boa tarde. Meu nome é Victor Melo, orientado pelo professor Fábio Rocha."
- Depois dela, você já está em movimento. O difícil é só começar.

---

## Resumo de 30 segundos do trabalho

> XBRL é o padrão global de relatório financeiro legível por máquina, e erros de validação são frequentes. Eu trato instância XBRL como artefato de software e defeito de validação como defeito de software. O objetivo é **caracterizar** esses defeitos — classe e frequência — usando o **Arelle**, processador certificado que já traz os conjuntos de regras da SEC, da União Europeia e do Reino Unido. Assim eu meço todas as jurisdições com a mesma ferramenta, não dependo de o regulador publicar relatório, e qualquer um reproduz. A ameaça principal que declaro é que só vejo instâncias já aceitas pelos reguladores. E o piloto tem critérios de decisão declarados **antes** de ver os dados.
