# Product images for TCG Collection Tracker

Prefer an exact product match and preserve manual overrides. Store the source, product ID, returned image URL and last check time; show a placeholder rather than guessing from a name.

## Multi-game and sealed products

- **TCGCSV:** This third-party public feed publishes daily TCGplayer catalog snapshots for singles, packs and boxes across game categories, without SKU data ([catalog guide](https://tcgcsv.com/)). The [Silver Tempest products feed](https://tcgcsv.com/tcgplayer/3/3170/products) returns `productId` and `imageUrl` for booster pack 283388 and booster box 283389.
- **Integration:** [TCGCSV documents restrictive CORS](https://tcgcsv.com/docs) and directs clients to ingest metadata into a backend database or cache rather than fetching it in the browser. Index each relevant group once per daily refresh and join by product ID, not SKU. The [sample image URLs](https://tcgcsv.com/tcgplayer/3/3170/products) still depend on TCGplayer’s CDN, so handle broken images independently of metadata refreshes.
- **Direct alternative:** TCGplayer offers [product media by product ID](https://docs.tcgplayer.com/reference/catalog_getproductmedia), but [its access guide](https://docs.tcgplayer.com/docs/getting-started) says it no longer grants new API access and existing users must comply with restrictions and attribution requirements.

## Pokémon singles

- **TCGdex:** Build a reverse index from the optional [`variants_detailed[].thirdParty.tcgplayer` product ID](https://tcgdex.dev/reference/card) to the card record. Verify set, collector number and language before accepting a match because [marketplace mappings can be missing or incorrect](https://tcgdex.dev/faq).
- **Display:** Append `/high.webp` to the returned card image base URL for detail views ([asset format](https://tcgdex.dev/assets)). Skip records without `image` and cache bulk API responses locally as the [FAQ](https://tcgdex.dev/faq) recommends.

## Magic singles

- **Scryfall:** [GET /cards/tcgplayer/:id](https://scryfall.com/docs/api/cards/tcgplayer) accepts regular and etched TCGplayer product IDs. Read [`image_uris` on the card or each double-sided face](https://scryfall.com/docs/api/cards), using [`thumb` for lists and `display` for details](https://scryfall.com/docs/api/images).
- **Presentation:** Keep full cards unaltered, preserve artist and copyright credits, and avoid overlays that obscure them ([Scryfall image rules](https://scryfall.com/docs/api)).

## Storage and rights

Cache catalog metadata separately from image files. Before enabling hotlinking, persistent image copies or redistribution, confirm permission for the intended use with each provider and rights holder. Do not treat public JSON or an open-source project license as a license to card art: [TCGdex’s terms](https://tcgdex.net/terms-and-conditions) distinguish Pokémon imagery from site content, and [Scryfall](https://scryfall.com/docs/api) identifies Wizards of the Coast as the copyright holder for Magic card images.
