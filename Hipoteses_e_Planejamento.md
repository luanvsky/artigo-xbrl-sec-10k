# Hipóteses e Planejamento — Artigo Engenharia de Software Experimental

**Disciplina:** PROCC0094 — Engenharia de Software Experimental  
**Aluno:** Victor Cesar Santos de Melo  
**Orientador:** Prof. Dr. Fábio Gomes Rocha  
**Data:** 28/10/2026  
**Trabalho:** Individual  
**Base:** Roteiro Experimental — *IA para a Galera Toda*, Cap. 8 (Methanias Colaço Júnior)  
**Entregável:** Hipóteses e Planejamento (até *Definir Instrumentação*)

---

## 1. Seleção de Contexto

**Artigo base:** SKRYPNYK, M.; IVANOVYCH, V. *Integration of XBRL Technology in Public Sector Financial Reporting: Implementation Barriers and Best Practices*. J. Appl. Comput. Sci. Math., v.20, n.40, p.10–17, 2026. DOI: 10.4316/JACSM.202601002.

**Lacuna (Gap):** O artigo mapeia barreiras qualitativas à implementação XBRL (4 dimensões, casos, framework 5 fases), mas **não mede defeitos reais em instâncias publicadas** — não há medição quantitativa de defeitos de validação, nem confiabilidade estatística.

**Gap para meu trabalho:** O artigo descreve *o que* falha (qualitativo); meu trabalho entrega **taxonomia de defeitos reais em instâncias XBRL publicadas (SEC), com confiabilidade estatística (κ de Cohen via Arelle) e pipeline reprodutível**.

---

## 2. Objetivos e Questões de Pesquisa

**Finalidade (primazia): Caracterizar** — descrever e classificar tipos, frequência e distribuição de defeitos de validação em instâncias XBRL publicadas.
**Foco do piloto:** 1 jurisdição (SEC), 1 trimestre, formulários 10-K.

| ID | Questão de Pesquisa | Hipótese associada |
|----|---------------------|--------------------|
| **RQ1** | Quais classes de defeito ocorrem e com que frequência? | H1, H2 |
| **RQ2** | A classificação é estável e reprodutível entre codificadores? | H3 |
| **RQ3** | O instrumento (Arelle) produz saída determinística? | H4 |

---

## 3. Hipóteses

| ID | Hipótese | Tipo |
|----|----------|------|
| **H1** | A classe **Estrutural** é a mais prevalente entre defeitos de validação em instâncias 10-K da SEC. | Descritiva |
| **H2** | A prevalência de defeitos **Estruturais** e de **Tipo de Dado** supera a soma das demais classes combinadas. | Comparativa |
| **H3** | A classificação via Arelle (regras EFM) apresenta **confiabilidade substancial** (κ ≥ 0,61) entre dois codificadores. | Confiabilidade |
| **H4** | A classificação via Arelle (regras EFM) é **determinística** (mesma instância → mesma saída). | Confiabilidade instrumental |

---

## 4. Variáveis (Definição Operacional)

| Variável | Tipo | Definição Operacional |
|----------|------|----------------------|
| **Classe de defeito** | Nominal (7 cat.) | Estrutural, Tipo de Dado, Cálculo, Fórmula, Dimensional, Extensão, Consistência |
| **Frequência relativa** | Quantitativa (razão) | `n_defeitos_classe / total_fatos_instância` |
| **κ de Cohen** | Contínuo [-1,1] | Concordância entre 2 codificadores em ~100 defeitos |
| **Determinismo** | Binário | Saída Arelle idêntica em 2 execuções da mesma instância |

---

## 5. Planejamento Experimental (Roteiro Cap. 8 — até *Definir Instrumentação*)

### 5.1 Objeto de Estudo
| Elemento | Definição |
|----------|-----------|
| **Objeto** | Instâncias XBRL publicadas (artefatos de software declarativos) |
| **Unidade de Análise** | Defeito de validação (ocorrência individual) |
| **População** | Instâncias 10-K XBRL publicadas na SEC (Financial Statement Data Sets) |
| **Amostra** | 50–100 instâncias 10-K de 1 trimestre SEC (Financial Statement Data Sets) |

### 5.2 Variáveis
Definidas na seção 4.

### 5.3 Hipóteses
Definidas na seção 3 (H1–H4).

### 5.4 Delineamento Experimental
| Aspecto | Decisão |
|---------|---------|
| **Tipo de estudo** | Observacional transversal (caracterização) + validação de instrumento |
| **Grupo único** | Sim (amostra única SEC, 1 trimestre) |
| **Controle** | Mesmo instrumento (Arelle 2.45.3), mesmas regras (EFM), mesma máquina |
| **Amostragem** | Censitária no trimestre (todas as 10-K disponíveis no Data Set) ou aleatória simples (n=100) |
| **Unidade de análise** | Defeito individual (ocorrência) |

### 5.5 Instrumentação *(entregável principal desta etapa)*

| Componente | Especificação |
|------------|---------------|
| **Instrumento principal** | **Arelle 2.45.3** — processador XBRL certificado (XBRL International) |
| **Conjunto de regras** | **EFM** (Edgar Filer Manual) — regras da SEC embarcadas no Arelle |
| **Nível de validação** | `efm-blocking` (pragmático) como baseline; `efm` (strict) como sensibilidade |
| **Saída do instrumento** | Log estruturado XML (`--logFile`) contendo: `messageCode`, `level`, `file`, `line`, `column` |
| **Mapeamento regra → classe** | Tabela `messageCode EFM` → 7 classes de defeito (construída na calibração) |
| **Codificação manual** | 2 codificadores independentes classificam ~100 defeitos aleatórios → κ de Cohen |
| **Determinismo** | 2 execuções consecutivas da mesma instância → comparação byte a byte do log XML |
| **Ambiente** | Python 3.x, Arelle 2.45.3 fixado, lxml/pandas, máquina única |
| **Registro** | Versão Arelle 2.45.3, hash SHA-256 de cada instância, seed fixa |

> **Nota crítica:** Arelle **não retorna exit code confiável** (issue #720). A leitura **deve** ser via log estruturado (`--logFile` XML), nunca via exit code.

---

## 6. Validação da Instrumentação (Pré-requisito para Coleta)

| Etapa | Critério de Aceite |
|-------|--------------------|
| **1. Determinismo** | 10 instâncias × 2 execuções → logs XML idênticos (byte a byte) |
| **2. Parseabilidade** | Log XML parseável; `messageCode`, `level`, `file` extraíveis em 100% dos eventos |
| **3. Cobertura de classes** | 7 classes representadas na saída real do Arelle (calibração em ~100 defeitos) |
| **4. Concordância (κ)** | 2 codificadores × ~100 defeitos → κ ≥ 0,61 (substancial) |
| **5. Mapeamento estável** | `messageCode` → classe estável entre codificadores (κ ≥ 0,61 no mapeamento) |

> **Critério de parada:** Se qualquer critério falhar → **não prosseguir para coleta**; redesenhar instrumento/taxonomia.

---

## Pendências para alinhar com orientador
- [ ] Trimestre SEC (sugestão: mais recente com pacote fechado)
- [ ] Nível EFM — `efm-blocking` (pragmático) baseline + `efm` (strict) sensibilidade

---

## Referências do Roteiro Experimental
- COLACO JR., Methanias. **IA para a Galera Toda: Agentes e Inovação Experimental Sem Código**. Cap. 8 — *Roteiro para Experimento*. Amazon, 2025.
- WOHLIN, C. et al. *Experimentation in Software Engineering*. Springer, 2012.
- KITCHENHAM, B.; CHARTERS, S. *Guidelines for Performing Systematic Literature Reviews in Software Engineering*. Keele Univ./Durham Univ., 2007 (EBSE).