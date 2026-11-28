# E2E report

- When: 2026-11-28 13:10:15 WIB
- Repo: https://github.com/furyoktria/ui-galleries
- Result: PASS (66/66 checks)

| check | result | detail |
|---|---|---|
| clone public repo into fresh HOME | pass |  |
| SKILL.md frontmatter has name and description | pass |  |
| navbar: row count matches manifest (496) | pass |  |
| navbar: no forbidden fields (prompts, code, images, descriptions) | pass | [] |
| navbar: slugs unique | pass | 0 duplicates |
| navbar: item-page URLs unique | pass | 0 duplicates |
| navbar: at least 446 items | pass | 496 |
| footer: row count matches manifest (776) | pass |  |
| footer: no forbidden fields (prompts, code, images, descriptions) | pass | [] |
| footer: slugs unique | pass | 0 duplicates |
| footer: item-page URLs unique | pass | 0 duplicates |
| footer: at least 698 items | pass | 776 |
| cta: row count matches manifest (521) | pass |  |
| cta: no forbidden fields (prompts, code, images, descriptions) | pass | [] |
| cta: slugs unique | pass | 0 duplicates |
| cta: item-page URLs unique | pass | 0 duplicates |
| cta: at least 468 items | pass | 521 |
| hero: row count matches manifest (573) | pass |  |
| hero: no forbidden fields (prompts, code, images, descriptions) | pass | [] |
| hero: slugs unique | pass | 0 duplicates |
| hero: item-page URLs unique | pass | 0 duplicates |
| hero: at least 515 items | pass | 573 |
| scrolltide: row count matches manifest (287) | pass |  |
| scrolltide: no forbidden fields (prompts, code, images, descriptions) | pass | [] |
| scrolltide: slugs unique | pass | 0 duplicates |
| scrolltide: item-page URLs unique | pass | 0 duplicates |
| scrolltide: at least 258 items | pass | 287 |
| 3dicons: row count matches manifest (211) | pass |  |
| 3dicons: no forbidden fields (prompts, code, images, descriptions) | pass | [] |
| 3dicons: slugs unique | pass | 0 duplicates |
| 3dicons: item-page URLs unique | pass | 0 duplicates |
| 3dicons: at least 189 items | pass | 211 |
| brief 'SaaS site with a mega menu' returns >= 3 | pass | 49 hits |
| brief 'SaaS site with a mega menu': every hit carries the AND tags | pass | [] |
| brief 'dark, animated footer' returns >= 3 | pass | 91 hits |
| brief 'dark, animated footer': every hit carries the AND tags | pass | [] |
| brief 'dark-mode pricing CTA' returns >= 1 | pass | 12 hits |
| brief 'dark-mode pricing CTA': every hit carries the AND tags | pass | [] |
| brief 'free scrolltide items only' returns >= 3 | pass | 6 hits |
| brief 'free scrolltide items only': every hit carries the AND tags | pass | [] |
| brief 'three.js-based scrolltide shader or component' returns >= 1 | pass | 2 hits |
| brief 'three.js-based scrolltide shader or component': every hit carries the AND tags | pass | [] |
| brief 'CC0 3D icon about money' returns >= 1 | pass | 8 hits |
| brief 'CC0 3D icon about money': every hit carries the AND tags | pass | [] |
| brief 'hero sections, keyword 'ai'' returns >= 1 | pass | 49 hits |
| brief 'hero sections, keyword 'ai'': every hit carries the AND tags | pass | [] |
| brief 'cross-source: anything tagged finance' returns >= 5 | pass | 97 hits |
| brief 'cross-source: anything tagged finance': every hit carries the AND tags | pass | [] |
| wrong tag 'fintech': no items, and the hint names the real tag 'finance' | pass | no tag 'fintech' in these sources. Nearest: finance (36) |
| the tag from the hint gives results | pass | 9 hits |
| 'megamenu' in navbar points to 'mega-menu' | pass | ["no tag 'megamenu' in these sources. Nearest: mega-menu (133)"] |
| 'e-commerce' in cta points to 'ecommerce' | pass | ["no tag 'e-commerce' in these sources. Nearest: ecommerce (65)"] |
| 'threejs' in scrolltide points to 'three-js' | pass | ["no tag 'threejs' in these sources. Nearest: three-js (8), three (7)"] |
| 'minimalist' in footer points to 'minimal' | pass | ["no tag 'minimalist' in these sources. Nearest: minimal (341)"] |
| over-constrained brief returns nothing and gives one hint per removable tag | pass | ["without 'finance': 1 match(es)", "without 'bento-box': 1 match(es)", "without '3d': 1 match(es)"] |
| hint "without 'finance': 1 match(es)" is true | pass | query without it: 1 |
| hint "without 'bento-box': 1 match(es)" is true | pass | query without it: 1 |
| hint "without '3d': 1 match(es)" is true | pass | query without it: 1 |
| a search with results has no hints | pass |  |
| --sort newest: every footer item has an ISO date, newest first | pass | 2026-10-08 .. 2023-09-30 |
| --sort newest on a source with no dates says so | pass | ['--sort newest has no effect: these sources give no date'] |
| --sample --seed is repeatable | pass |  |
| --sample differs from the first 8 and from another seed | pass | Framer Configurator, Frameship, Smart2start |
| sampled gallery pages respond 2xx/3xx | pass | 16/16 |
| sampled live sites mostly respond (>= 70%) | pass | 9/10 |
| liquid-glass is MIT on npm | pass | 0.1.1 |

## Sampled references (HTTP status)

| source | name | gallery | live site |
|---|---|---|---|
| navbar | Meter | [200](https://www.navbar.gallery/navbar/meter) | [200](https://www.meter.com/) |
| navbar | Frontify | [200](https://www.navbar.gallery/navbar/frontify) | [200](https://www.frontify.com/en) |
| footer | Giga Energy | [200](https://www.footer.design/sites/giga-energy) | [200](https://www.gigaenergy.com/) |
| footer | NewWorld | [200](https://www.footer.design/sites/newworld) | [200](https://newworld.inc/) |
| cta | backlog.design | [200](https://www.cta.gallery/cta/backlog-design) | [000](https://backlog.design/coaching) |
| cta | Saracajner | [200](https://www.cta.gallery/cta/saracajner) | [200](https://saracajner.com/) |
| scrolltide | Glacier | [200](https://www.scrolltide.co/templates/glacier) | - |
| scrolltide | Aurora | [200](https://www.scrolltide.co/templates/aurora) | - |
| scrolltide | Particle Globe | [200](https://www.scrolltide.co/components) | - |
| scrolltide | Scroll Key | [200](https://www.scrolltide.co/components) | - |
| 3dicons | Yuan | [200](https://3dicons.co/icons/5fdffa-yuan) | - |
| 3dicons | 3d coin | [200](https://3dicons.co/icons/b801dc-3d-coin) | - |
| hero | Tailkits | [200](https://supahero.io/hero/tailkits) | [200](https://tailkits.com/ui/) |
| hero | Lovart | [200](https://supahero.io/hero/lovart) | [200](https://www.lovart.ai/) |
| navbar | Ramp | [200](https://www.navbar.gallery/navbar/ramp) | [200](https://ramp.com/welcome) |
| cta | Atbitcoin | [200](https://www.cta.gallery/cta/atbitcoin) | [200](https://atbitcoin.com/) |
