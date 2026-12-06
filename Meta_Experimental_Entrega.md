# Meta Experimental — Entrega para Engenharia de Software Experimental

**Disciplina:** PROCC0094 — Engenharia de Software Experimental (Turma 01, 2026.2)  
**Professor:** Dr. Methanias Colaço Júnior  
**Aluno:** Victor Cesar Santos de Melo  
**Orientador:** Prof. Dr. Fábio Gomes Rocha  
**Prazo:** 30/09/2026  
**Tema:** Mineração de defeitos em relatórios XBRL: uma análise empírica de padrões de erro em diferentes jurisdições

---

## 1. Meta Experimental

### 1.1 Objeto de Análise
**Produto** — Instâncias XBRL publicadas (artefatos de software declarativos que declaram fatos financeiros contra uma taxonomia). O objeto de estudo são os **defeitos de validação** nesses artefatos.

### 1.2 Finalidade do Estudo
**Primazia: Caracterizar** — descrever e classificar tipos, frequência e distribuição de defeitos de validação em instâncias XBRL publicadas.  
**Secundário:** Comparar perfis de defeitos entre jurisdições (SEC/EUA, ESMA/UE, HMRC/UK).

### 1.3 Foco — Variáveis de Interesse

| Variável | Tipo | Operacionalização |
|----------|------|-------------------|
| **Classe de defeito** | Qualitativa (nominal) | Estrutural, Tipo de dado, Cálculo, Fórmula, Dimensional, Extensão, Consistência |
| **Frequência** | Quantitativa | Contagem de defeitos por classe / total de fatos |
| **Jurisdição** | Qualitativa (nominal) | SEC/EFM, ESMA/ESEF, HMRC/UK |
| **Gravidade** | Qualitativa (ordinal) | Erro / Aviso (conforme validador) |

> **Nota:** Causa-raiz não é observável na saída do validador (Arelle) — requer julgamento humano. Fica fora do escopo do piloto.

---

## 2. Meta Experimental

### 2.1 Pergunta de Pesquisa
> **É possível medir defeitos de validação em instâncias XBRL publicadas de forma estável, classificável e reprodutível, e qual o perfil de prevalência por classe em uma amostra da SEC?**

### 2.2 Objetivos Específicos (GQM)

| Goal | Pergunta | Métrica |
|------|----------|---------|
| **Caracterizar** defeitos de validação em instâncias XBRL publicadas | RQ1: Quais classes de defeito ocorrem e com que frequência? | Frequência absoluta e relativa por classe |
| | RQ2: Como a prevalência varia entre jurisdições? | Frequência por classe × jurisdição |
| **Validar instrumento** | RQ3: A classificação é estável e reprodutível? | κ de Cohen entre 2 codificadores; determinismo do Arelle |

---

## 3. Validação

| Frente | O que estabelece |
|--------|------------------|
| **1. Determinismo** | Rodar 2× a mesma instância no Arelle → saídas idênticas |
| **2. Concordância (κ)** | 2 codificadores classificam ~100 defeitos → κ de Cohen ≥ 0.61 |
| **3. Triangulação** | Mesmo instrumento (Arelle) + mesmas regras (EFM/ESEF/HMRC) em jurisdições diferentes |
| **4. Reprodutibilidade** | Scripts, versões (Arelle 2.45.3), seeds, hashes das instâncias publicados |
| **Transparência negativa** | Declarar o que **não** se conclui (ex: causalidade, qualidade contábil) |

---

## 4. Primeiro Estudo Piloto

**Objetivo:** Validar instrumento (Arelle) e taxonomia de defeitos antes de medir em escala.

| Fase | Atividade | Critério de Decisão |
|------|-----------|---------------------|
| **0. Instrumentação** | Rodar Arelle 2.45.3 (EFM/ESEF/HMRC) em 5 instâncias | Saída traz código de regra + gravidade + elemento de forma parseável |
| **1. Determinismo** | Validar 10 instâncias 2× | Saídas idênticas |
| **2. Amostra** | Baixar 1 trimestre SEC (50-100 10-K) via Financial Statement Data Sets | Hashes registrados, reprodutível |
| **3. Calibração** | 2 codificadores classificam ~100 defeitos contra taxonomia (7 classes) | Classes existem na saída real? Sobra "outros"? |
| **4. Concordância** | κ de Cohen na subamostra | κ ≥ 0,61 → taxonomia utilizável; κ < 0,41 → redesenhar |
| **5. Execução** | Aplicar mapeamento à amostra completa | Primeiro perfil de prevalência por classe |

**Escopo do piloto:** SEC, 1 trimestre, 10-K, apenas **classes de defeito** (não causa-raiz).  
**Fora do piloto:** Comparação transjurisdicional, série temporal, causa-raiz, classificador automático.

---

## 5. Ameaças à Validade (e mitigação)

| Ameaça | Mitigação |
|--------|-----------|
| **R1: Jurisdição ≠ Qualidade** | Comparar apenas classes presentes em **todos** conjuntos de regras (núcleo comum: Estrutural, Tipo, Cálculo, Fórmula, Dimensional). Extensão = específica de programa. |
| **R2: Só vê o que passou no filtro** | Instâncias publicadas já passaram pelo validador do regulador → mede **conformidade residual**. Declarar explicitamente. |
| **R3: Um codificador = opinião** | **Dois codificadores** + κ de Cohen. Se κ < 0,41 → redesenhar taxonomia. |
| **R4: Escopo > semestre** | Piloto = 1 jurisdição (SEC), 1 trimestre, 1 trimestre. Restante = trabalho futuro. |

---

## 6. Instrumento e Ambiente

| Item | Especificação |
|------|---------------|
| **Validador** | **Arelle 2.45.3** (certificado XBRL International) |
| **Conjuntos de regras** | EFM (SEC), ESEF (ESMA), HMRC (UK) — embarcados no Arelle |
| **Dados** | SEC Financial Statement Data Sets (trimestral, bulk) |
| **Ambiente** | Python 3.x, Arelle 2.45.3, lxml/pandas — máquina única |
| **Registro** | Versão Arelle 2.45.3 fixada; hashes das instâncias; seed fixa |

> **Nota técnica:** Arelle não retorna exit code confiável → ler **log estruturado** (`--logFile`, formato XML).

---

## 7. Cronograma (até 30/09)

| Etapa | Prazo |
|-------|-------|
| Instrumentação + Determinismo (Fases 0-1) | 29/09 |
| Amostra SEC + Calibração taxonomia (Fases 2-3) | 29/09 |
| Concordância κ (Fase 4) + Execução (Fase 5) | 30/09 |
| Redação final + PDF | 30/09 |

---

## 8. Decisões Pendentes (para alinhar com orientador)

- [ ] **Individual ou em grupo?** (define quem é o 2º codificador para κ)
- [ ] **Trimestre SEC** — sugestão: mais recente com pacote fechado
- [ ] **Nível EFM** — `efm` (strict) vs `efm-blocking` (pragmático) — recomendado: **pragmático** como baseline, strict como sensibilidade

---

**Referências de apoio**

- Arelle — processador XBRL certificado: <https://arelle.readthedocs.io/en/latest/>
- SEC Financial Statement Data Sets: <https://www.sec.gov/data/financial-statements/aqfs.pdf>
- Arelle 2.45.3 — <https://arelle.readthedocs.io/en/latest/>
- Wohlin et al., *Experimentation in Software Engineering* (taxonomia de desenhos, ameaças à validade)