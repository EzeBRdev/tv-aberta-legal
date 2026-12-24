![TV Aberta Legal](assets/banner.svg)

# TV Aberta Legal

Catálogo curado de canais brasileiros **gratuitos e oficiais** — TV pública, Legislativo, Judiciário, educação e rádios públicas — cada canal com **prova da fonte oficial**. Inclui um player web simples que aponta para as transmissões oficiais.

## O projeto em imagens

![Capa do TV Aberta Legal](assets/capa.png)

*Capa do projeto: canais brasileiros gratuitos e oficiais, com prova da fonte.*

![Player web com os 76 canais confirmados](assets/player-web.png)

*Player web: escolha um canal e abra a transmissão oficial do dono do canal.*

![Catálogo de canais confirmados](assets/catalogo-canais.png)

*Catálogo confirmado: cada canal tem ficha de prova em [`canais/`](canais/).*

## O que é

- Uma lista pequena e provada de canais públicos com transmissão oficial gratuita na internet.
- Cada canal tem uma ficha em [`canais/`](canais/) com a página oficial, a data da conferência e quem conferiu.
- [`catalogo.json`](catalogo.json) e [`lista.m3u`](lista.m3u) são gerados das fichas confirmadas.
- Canais ainda sem prova completa ficam em [`canais-a-confirmar.md`](canais-a-confirmar.md), fora da lista principal.

## O que NÃO é — regras de legalidade

1. **Nenhum canal pago "grátis".** Se o canal cobra assinatura em qualquer lugar, ele não entra.
2. **Nenhuma URL com usuário/senha** de terceiro (Xtream, `get.php` com credencial, token).
3. **Nenhum contorno** de DRM, geobloqueio, login ou paywall.
4. **Nenhuma retransmissão própria:** este projeto não hospeda nem redistribui sinal. Ele aponta para a transmissão oficial ou para o player que o próprio dono do canal libera.
5. **FAST (Pluto TV, Samsung TV Plus etc.) só como link** para o app/site oficial. Extrair streams internos é proibido neste projeto, mesmo sendo gratuitos.
6. **Canal sem prova = canal fora.** Na dúvida, não entra.

O [iptv-org](https://github.com/iptv-org/iptv) é usado apenas como índice de descoberta de nomes. Nenhum canal entra só porque está lá: cada um passa pelo checklist do [CONTRIBUTING.md](CONTRIBUTING.md) e é conferido na fonte oficial da instituição dona.

## Como usar

- Abra [`player-web/index.html`](player-web/index.html) no navegador e escolha um canal — ele abre a transmissão oficial.
- Ou use [`lista.m3u`](lista.m3u) num player compatível. Observação honesta: vários canais oficiais transmitem pela página oficial ou pelo YouTube oficial, que nem todo player M3U toca direto. A ficha de cada canal diz o tipo de acesso.

## Atualização automática

Um GitHub Actions roda todo dia conferindo se os links oficiais continuam vivos e atualiza [`status.json`](status.json) com a data da conferência. Ele **nunca adiciona canal novo sozinho** — canal novo só entra com ficha de prova e revisão, conforme o CONTRIBUTING.

## Licença e avisos

Código sob licença [MIT](LICENSE). Nomes, marcas e sinais dos canais pertencem aos respectivos donos. Este projeto não é afiliado a EBC, Câmara dos Deputados, Senado Federal, STF, MEC ou qualquer emissora. Se uma instituição pedir a remoção de um canal, ele é removido e o pedido é registrado na ficha.
