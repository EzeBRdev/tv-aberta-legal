# Como contribuir

## Regra de ouro

Só entra canal **gratuito, oficial e provado**. Na dúvida, não entra.

## Checklist legal de canal novo

Antes de propor um canal, confira todos os itens:

- [ ] O dono do canal é uma instituição/empresa identificável.
- [ ] A transmissão ao vivo é gratuita e pública na página/app oficial do dono.
- [ ] Não precisa de login pago, credencial, token nem contorno de DRM/geobloqueio.
- [ ] O link proposto é a página oficial (ou stream que a própria instituição publica/documenta) — nunca um stream extraído/escondido.
- [ ] Não é canal pago em nenhum lugar, nem FAST com stream extraído (FAST só como link oficial).

Se qualquer item falhar, o canal é recusado.

## Ficha de prova obrigatória

Cada canal confirmado tem uma ficha em `canais/<nome>.md`:

```markdown
# Nome do canal

- **Instituição dona:** ...
- **Página oficial ao vivo:** https://...
- **Tipo de acesso:** página oficial / YouTube oficial / app oficial / stream público documentado
- **Categoria:** público / legislativo / judiciário / educação / rádio
- **Conferido em:** AAAA-MM-DD
- **Conferido por:** nome ou conta
- **Observações:** horário da live, região, cadastro gratuito etc.
```

Sem ficha completa, o canal não entra em `catalogo.json` nem em `lista.m3u`. Ficha com mais de 90 dias sem reconferência volta para `canais-a-confirmar.md`.

## Fluxo

1. Abra uma issue propondo o canal, com o link da página oficial.
2. Alguém confere o checklist na fonte oficial (não vale só estar no iptv-org ou em lista de terceiros).
3. Crie a ficha e adicione o canal em `catalogo.json`.
4. Uma segunda pessoa revisa a ficha de forma independente.
5. O mantenedor aprova e faz merge. O Actions passa a vigiar o link.

## O que nunca mandar

Lista pirata, URL com senha, canal pago, stream extraído de serviço FAST ou de página com DRM, e qualquer contorno de geobloqueio. PR assim é fechado sem merge.
