# Pacote de decisões — Prof. Fábio Gomes Rocha (v2 atualizada)

Preparado em 11/12/2026, depois do upload ao GitHub. **Nada foi enviado.**
Esta v2 substitui a v1 de 09:35 (`pacote-decisoes-prof-fabio.md`) onde houver
conflito — a v1 ainda dizia “nada no GitHub”, o que não é mais verdade.
Prazo-âncora: submissão do artigo completo XBRL em **20/12/2026**.

## O que mudou desde a v1 (11/12, depois das 09:35)

1. **Textos no GitHub:** os 14 arquivos de texto do XBRL foram para a
   `master` de `luanvsky/artigo-xbrl-sec-10k`, commit
   `27c039a30cfc3f1b60be3395f0384389d859ef15` (`.tex` PT/SBSI/EN/EN completo,
   `.md` PT/EN corrigidos, `.bib` e pasta `correcoes/`), com sua aprovação.
2. **PDFs compilados e entregues no chat:** PT completo (25 págs., 24 refs),
   SBSI (22 págs., 24 refs), EN completo (23 págs., [1]–[24]) e EN curto
   (13 págs.). Você confirmou que a versão EN de submissão é a **tradução
   completa**, não a curta. Os PDFs **não** foram ao GitHub por essa via —
   o envio manual deles ainda não consta como feito.
3. **Patch Landis/Basili preparado, NÃO aplicado**
   (`correcoes/xbrl/patch-landis-basili-preparado.md`):
   - Landis & Koch (1977), *Biometrics* 33(1), 159–174, DOI 10.2307/2529310 —
     citado no texto, sem entrada na lista. Texto da entrada pronto.
   - “Basili et al., 1996” no texto × entrada de autor único (ICSE 1996,
     pp. 442–449). Correção mínima proposta: texto → “Basili, 1996”.
   - **DOI do Basili corrigido na verificação:** o atual
     10.1109/ICSE.1996.493416 é de outro artigo do mesmo proceedings
     (Kontio, pp. 201–209); o do capítulo do Basili é
     **10.1109/ICSE.1996.493439**. Ao aplicar: 3 `.tex`, `.bib` e 2 `.md`.

## Decisões pedidas ao Prof. Fábio

### XBRL completo (PT + EN completo) — para 20/12

- [ ] **Motivo prático do piloto no 2º trimestre:** o texto explica o piloto
  como calibração independente (mesma configuração/seed, sem agregar ao
  estudo do 1º trimestre). Confirmar se basta ou se houve outro motivo.
- [ ] **Códigos em H1/H2** (`ESTRUTURA_SCHEMA`, `TIPO_FORMATO`) e o parágrafo
  do piloto (§3.2.4 e versão curta §4.1): aprovar?
- [ ] **Landis & Koch (1977):** acrescentar a entrada pronta ao patch?
- [ ] **Basili (1996):** trocar “Basili et al.” → “Basili” no texto (obra do
  ICSE, autor único) e corrigir o DOI para 493439? Alternativa, se a obra
  pretendida for Basili, Briand & Melo (1996, IEEE TSE): trocar a entrada.
- [ ] **Versão SBSI:** confirmar afiliação/e-mail do Victor para substituir
  o placeholder atual (“Instituição do Autor 1 -- victor.melo@email.com”),
  confirmar {fabio.rocha,methanias.colaco}@ufs.br e se a versão SBSI
  (ainda em classe `article`, sem o template oficial SBC) é o formato da
  submissão de 20/12 ou se vale o PT completo.

Já resolvido, sem decisão: SEC EFM v78 com URL verificada (v79 não
substitui), §3.4 com 11 classes, “Nota ao autor” removida, financiamento
mantido. ESEM/short paper, Cloud e SBES: decisões da v1 seguem valendo
(Tabela 1 × 4.4; hipóteses do short; renumeração IEEE e documento da CGU
no Cloud; Tabela VI; autoria no Cloud; nomes/e-mails no SBES) — texto
completo na v1, não repetido aqui para não duplicar.

## Mensagem pronta (rascunho — não enviada)

> Olá, professor Fábio, tudo bem?
>
> Estou fechando o XBRL para a submissão de 20/12. As referências foram
> preenchidas e os PDFs compilados em PT e na tradução completa em EN;
> os textos já estão na master do repositório. Juntei as decisões que
> preciso do senhor numa lista só:
>
> 1. O piloto usou o 2º trimestre como calibração independente (mesma
>    configuração e seed, sem somar ao estudo do 1º trimestre). Houve
>    algum motivo prático para o trimestre diferente, ou essa explicação
>    basta? E aprova os códigos ESTRUTURA_SCHEMA/TIPO_FORMATO em H1/H2
>    e o parágrafo do piloto?
> 2. Landis e Koch (1977) está citado sem entrada na lista — preparei a
>    entrada (Biometrics 33(1), DOI 10.2307/2529310). Posso acrescentar?
> 3. O texto cita “Basili et al., 1996”, mas a entrada é do Basili sozinho
>    (ICSE 1996) e o DOI atual aponta para outro artigo do proceedings.
>    Proponho trocar para “Basili, 1996” e corrigir o DOI para
>    10.1109/ICSE.1996.493439. Confirma?
> 4. Na versão SBSI ainda há placeholder na minha afiliação/e-mail e
>    falta o template oficial SBC. Qual formato devo usar na submissão
>    de 20/12 e qual e-mail/afiliação confirmo no cabeçalho?
>
> Cloud, SBES e short paper do ESEM seguem como na lista que preparei
> (dados reais com Alisson/Erik; CGU e ordem das referências; venue do
> SBES com o Prof. Michel). Se preferir, levo os PDFs numa conversa
> rápida esta semana. Obrigado, Victor

## Antes de enviar (só você decide)

- [ ] Revisar os PDFs (PT completo + EN completo são o par de submissão).
- [ ] Confirmar o e-mail/afiliação a usar no cabeçalho SBSI — no seu
  calendário consta victorcsdmelo@gmail.com; confirmar se é esse ou um
  institucional. Não inventei esse dado na mensagem acima.
- [ ] Escolher o canal e enviar. Nada foi enviado por mim.
- [ ] Enviar manualmente os 4 PDFs ao GitHub, se quiser mantê-los lá.
