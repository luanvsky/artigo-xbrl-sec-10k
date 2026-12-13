# XBRL NIRE — correção Landis/Basili pronta + parágrafo revisado do e-mail

Preparado em 12/12/2026 (sábado). **Nada foi alterado no artigo, no Overleaf
nem enviado.** Serve para uma única decisão sua: aprovar o parágrafo revisado
abaixo no e-mail aos Profs. Fábio e Methanias, para que a resposta deles
resolva tudo antes da aula de quarta, 16/12 — deixando quinta, 17/12, como
folga antes da submissão no JEMS até sexta, 18/12/2026.

## O que foi conferido hoje nas versões anônimas (PT e EN)

Arquivos: `~/workspace/dissertacao/correcoes/xbrl/pronto-submissao/nire-anonimo/{pt,en}/`
(12 páginas cada, 23 referências numeradas em cada uma).

1. **Landis e Koch (1977) é citado no texto, mas não está na lista.**
   - PT: 1 menção — "O limiar de 0,61 segue a escala de concordância
     substancial de Landis e Koch (1977)".
   - EN: 2 menções — H3 ("per Landis and Koch, 1977") e análise
     ("kappa ≥ 0.61 (Landis and Koch, 1977)").
   - Nenhum `\bibitem` de Landis nas duas listas de 23 itens.
2. **"Basili et al. (1996)" aponta para entrada de autor único.**
   - PT: 2 ocorrências (introdução e Ameaças à Validade).
   - EN: 1 ocorrência (Threats to Validity). As citações de 1986 e 1994
     estão corretas como "et al." (3 autores nas entradas).
3. **Colaço Júnior et al. (2022) continua citado** em terceira pessoa, de
   forma neutra, por orientação do Prof. Methanias — é o único ponto de
   julgamento de anonimato que resta no checklist de submissão. O rascunho
   atual do e-mail não menciona esse ponto nem o Landis/Basili; se for
   enviado como está, a resposta dos professores resolve idioma e as duas
   autocitações removidas, mas a CON-313 continua aberta até quarta.

## Correção pronta para aplicar (após o aval dos professores)

Não aplicar unilateralmente: é decisão dos coautores, como já combinado.

### 1. Acrescentar a referência (vira 24 referências)

Referência verificada: Landis, J. R.; Koch, G. G. The measurement of
observer agreement for categorical data. Biometrics, v. 33, n. 1,
p. 159–174, 1977. DOI: 10.2307/2529310 (PubMed PMID 843571).

No `.tex` (PT e EN), inserir entre Henderson et al. ([15]) e Skrypnyk &
Ivanovych (hoje [16]), na ordem alfabética atual:

```latex
\bibitem{landis1977measurement}
LANDIS, J. R.; KOCH, G. G. The measurement of observer agreement for
categorical data. Biometrics, v. 33, n. 1, p. 159--174, 1977.
DOI: 10.2307/2529310.
```

E no `.bib` de cada versão:

```bibtex
@article{landis1977measurement,
  author  = {Landis, J. Richard and Koch, Gary G.},
  title   = {The measurement of observer agreement for categorical data},
  journal = {Biometrics},
  volume  = {33},
  number  = {1},
  pages   = {159--174},
  year    = {1977},
  doi     = {10.2307/2529310}
}
```

Efeito: as referências hoje [16]–[23] renumeram para [17]–[24]. As citações
no texto são autor-ano em texto puro, então nenhuma citação no corpo muda.
São cerca de 3 linhas a mais na lista; recompilar e reconferir se continua
em 12 páginas (corpo de 10 + referências) antes de subir ao JEMS. Se
estourar, a alternativa é encurtar uma referência com URL longa, não cortar
a do Landis.

### 2. Trocar "Basili et al. (1996)" por "Basili (1996)"

- PT: 2 trocas (introdução: "Basili, Selby e Hutchens, 1986; Basili, 1996";
  Ameaças: "(Basili, 1996)").
- EN: 1 troca ("(Basili, 1996)").
- Não mexer em 1986 nem 1994.

### 3. Depois de aplicar

- Atualizar o projeto no Overleaf (o link do e-mail precisa mostrar a
  versão corrigida, ou o e-mail deve dizer que a correção entra após o aval).
- Atualizar a contagem no e-mail e no checklist: 24 referências, não 23.
- Não subir as versões anônimas ao GitHub público antes de 22/02/2027.

## Parágrafo revisado para o e-mail aos professores

Substitui o parágrafo do meio do rascunho em
`~/workspace/dissertacao/email-professores-submissao-sbsi-nire.md`
(para Prof. Fábio Gomes Rocha e Prof. Methanias Colaço Júnior).
Acrescenta os dois pontos que faltavam, sem alongar muito:

> Para preservar o anonimato, removi duas autocitações identificadoras,
> ficando 23 referências. Mantive, em terceira pessoa e de forma neutra, a
> citação a Colaço Júnior et al. (2022), por ser a referência do roteiro de
> experimento — podem confirmar se fica assim? Também notei dois ajustes de
> citação para aprovar: Landis e Koch (1977), citado no limiar do kappa,
> ainda não está na lista de referências (entraria como a 24ª), e o texto
> cita "Basili et al. (1996)" para uma entrada só do Basili (passaria a
> "Basili (1996)"). Com o aval de vocês, aplico os dois e atualizo o
> Overleaf. Por fim, opinam se submetemos em português ou inglês?

Com esse parágrafo, uma resposta dos professores fecha: idioma (CON-312),
autocitações + Colaço et al. 2022 + Landis/Basili (CON-313). A aula de
quarta, 16/12, com o Prof. Methanias vira só confirmação presencial, e
quinta fica livre para compilar, conferir as 12 páginas e subir ao JEMS
sem correria na sexta, 18/12.
