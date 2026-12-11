# Patch preparado (NÃO aplicado) — Landis & Koch (1977) e Basili (1996) no XBRL

Preparado em 11/12/2026 para revisão do Victor. **Nada foi alterado nos
arquivos pronto-submissao** — aguardando a decisão do Victor (pergunta feita
em chat às 14:12 UTC de 11/12: acrescentar/alinha­r, ou confirmar antes com
Prof. Fábio e Prof. Methanias?).

## 1. Landis e Koch (1977) — citado sem entrada na lista

Verificado na web em 11/12/2026 (PubMed PMID 843571; JSTOR stable 2529310;
eurekamag/CiNii):
J. Richard Landis & Gary G. Koch, "The Measurement of Observer Agreement
for Categorical Data", *Biometrics* 33(1), p. 159–174, março de 1977,
DOI 10.2307/2529310.

Onde é citado: PT (`Artigo_XBRL_pt-BR.tex`, 2 ocorrências: §3.x H3 e §4.x)
e EN completo (`Artigo_XBRL_en-US.tex`, 3 ocorrências, incluindo o comentário
`% Pending:` no cabeçalho da bibliografia). Também na versão SBSI.

Texto exato a inserir (mesmo estilo das demais entradas), na ordem
alfabética das fontes acadêmicas — depois de `henderson2012determinants`
e antes de `skrypnyk2026integration`:

```latex
\bibitem{landis1977measurement}
LANDIS, J. R.; KOCH, G. G. The measurement of observer agreement for
categorical data. \textbf{Biometrics}, v.~33, n.~1, p.~159--174, 1977.
DOI: 10.2307/2529310.
```

BibTeX equivalente (para `references.bib` do en-completo):

```bibtex
@article{landis1977measurement,
  author  = {Landis, J. Richard and Koch, Gary G.},
  title   = {The Measurement of Observer Agreement for Categorical Data},
  journal = {Biometrics},
  volume  = {33}, number = {1}, pages = {159--174}, year = {1977},
  doi     = {10.2307/2529310}
}
```

Efeito colateral a ajustar ao aplicar: `\begin{thebibliography}{24}` →
`{25}` nos arquivos com a lista embutida (PT completo, SBSI e EN completo),
e remover o comentário `% Pending: Landis and Koch (1977)...` do
`Artigo_XBRL_en-US.tex`.

## 2. Basili (1996) — "Basili et al." no texto × entrada de autor único

A entrada atual está completa e confere com a fonte (McMaster Experts /
Crossref): V. R. Basili (autor único), "The Role of Experimentation in
Software Engineering: Past, Current, and Future", *Proceedings of the 18th
International Conference on Software Engineering (ICSE 1996)*, Berlin,
p. 442–449, IEEE Computer Society.

O problema é só no texto: "Basili et al., 1996" (3 ocorrências em cada
arquivo: `Artigo_XBRL_pt-BR.tex`, `Artigo_XBRL_SBSI_submissao.tex` e
`Artigo_XBRL_en-US.tex`). Correção mínima proposta, sem inventar coautores:
trocar "Basili et al., 1996" → "Basili, 1996" (PT) e "Basili et al., 1996" →
"Basili, 1996" (EN), mantendo a entrada como está.

Alternativa se o Prof. Fábio/Methanias tiverem outra obra de 1996 em mente
(ex.: Basili, Briand & Melo, 1996, "A validation of object-oriented design
metrics...", IEEE TSE 22(10):751–761): trocar a entrada — mas o contexto
das citações (GQM/desenho experimental) casa com o capítulo do ICSE.

DOI resolvido em 11/12/2026 (verificação web nesta etapa): o DOI atual nos
arquivos, 10.1109/ICSE.1996.493416, pertence a outro artigo do mesmo
proceedings — Kontio, "A case study in applying a systematic method for
COTS selection", pp. 201–209 (múltiplos registros Crossref). O DOI correto
do capítulo do Basili (pp. 442–449) é **10.1109/ICSE.1996.493439**,
confirmado em vários registros Crossref que ligam título, autor, ano e
páginas 442–449 a esse DOI. Ao aplicar, trocar 493416 → 493439 nos 3 `.tex`,
nos `.bib` (pt, en, en-completo) e nos 2 `.md` corrigidos.

## 3. Ao aplicar (somente com o "sim" do Victor)

1. Inserir a entrada Landis nos 3 `.tex` (PT completo, SBSI, EN completo) e
   no `references.bib` do en-completo; `{24}` → `{25}`.
2. Trocar "Basili et al." → "Basili" nas 9 ocorrências de texto.
3. Corrigir o DOI do Basili: 493416 → 493439 (já verificado, ver §2).
4. Recompilar PT, SBSI e EN completo (2 passadas) e conferir: 25 referências,
   sem citação quebrada, numeração [1]–[25].
