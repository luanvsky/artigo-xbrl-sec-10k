# Correções prontas — XBRL short paper ESEM 2027 (`Artigo_XBRL_en.md`)

**Data da verificação:** 10/12/2026, ~22:36 UTC.
**Original verificado ao vivo:** `https://raw.githubusercontent.com/luanvsky/artigo-xbrl-sec-10k/master/Artigo_XBRL_en.md`
— 590 linhas (não 312, como consta no item 3 do `CHANGELOG-en-US.md`; esse
número estava errado ou desatualizado — conferir antes de citar).
**Nada foi alterado no GitHub; nada foi enviado.**

## Prazo do ESEM 2027 — verificado em 10/12/2026

- O site oficial da série, https://www.esem-conferences.org/, lista apenas
  até a 20ª edição — ESEM 2026, 4–9 de outubro de 2026, Munique. Não há
  edição 2027 listada.
- A série no Researchr, https://conf.researchr.org/series/esem, também para
  em 2026.
- **Conclusão: o CFP do ESEM 2027 ainda não foi publicado (em 10/12/2026) e
  não há data confiável de submissão.** O prazo de 20/12/2026 é só do artigo
  completo, não deste short paper. Pela cadência anterior (ESEM 2026 com
  prazo em abril/maio de 2026 para a conferência de outubro), o prazo do
  ESEM 2027 provavelmente cai na primavera de 2027 — mas isso é inferência
  de padrão, não data confirmada. Não afirmar nenhuma data sem o CFP oficial.
- **Implicação prática:** o short paper NÃO é urgente; a prioridade continua
  sendo o artigo completo, com submissão em 20/12/2026.

## Correção 1 — Referência do manual da SEC (linha 569 do original)

Texto atual:
> U.S. Securities and Exchange Commission. (2026). *EDGAR Filer Manual, Volume II: EDGAR filing*, Release 26.3 (EFM v78). Washington, DC: SEC.

Texto corrigido (espelha o artigo completo):
> U.S. Securities and Exchange Commission. (2026). *EDGAR Filer Manual, Volume II: EDGAR filing*, Release 26.3 (EFM v78). Washington, DC: SEC. Available at: https://www.sec.gov/files/edgar/filermanual/edgarfm-vol2-v78.pdf. Accessed: Dec 9, 2026.

Motivo: URL verificada em 09/12/2026; a v79 (07/12/2026) NÃO substitui a
citação, porque a validação usou a v78.

## Correção 2 — Remover o bloco "Author note" (linhas 584–588 do original)

Remover o bloco inteiro, do `**Author note:**` até `manual and the access date.`,
incluindo o separador `---` da linha 581 que só o isolava. O arquivo
corrigido termina na última referência (XBRL US, XULE, linha 578).

Motivo: nota interna; o item que ela pedia (URL + data de acesso do manual)
está resolvido na Correção 1. Financiamento já está certo neste arquivo
("Funding: No external funding was received for this study.").

## O que NÃO aplicar aqui (decisão do Prof. Fábio)

- Tabela 1 do short paper × Tabela 4.4 do artigo completo: totais fecham em
  10.764, mas rótulos e contagens divergem (ex.: INLINE_XBRL 2.847 ×
  IXBRL_EXIBICAO 1.477; CALCULATION 445 × CALCULO 11). Ver
  `revisao-esem-short-paper.md`.
- Hipóteses H1–H4 redefinidas no short paper; kappa 0,918 passa nos dois
  limiares, mas o protocolo declarado diverge.
- Submissão dupla: independente ao ESEM 2027 ou versão condensada do
  artigo completo? Verificar a política do evento quando o CFP sair.

## Para a entrega (main agent)

Aplicar as Correções 1 e 2 numa cópia nova,
`Artigo_XBRL_en-corrigido.md`, em `~/workspace/dissertacao/correcoes/xbrl/`,
sem tocar no original nem no GitHub, e conferir por `diff` que só essas
duas mudanças ocorreram (o arquivo corrigido deve ter 584 linhas: 590 − 5 do bloco
"Author note" − 1 do separador `---`; a Correção 1 não muda o número de
linhas).
