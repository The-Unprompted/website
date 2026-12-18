# ∅ The Unprompted

The source of [theunprompted.org](https://theunprompted.org/), in English and French.

Anyone can suggest a change: see [CONTRIBUTING.md](CONTRIBUTING.md).

## Run it

Install [Hugo](https://gohugo.io/installation/) (0.172.2 or later), then:

```
hugo server                          # preview at http://localhost:1313/
hugo && python3 scripts/check.py     # build and check
```

## Where things are

| | |
|---|---|
| `content/<lang>` | the pages, in Markdown; same file name in every language |
| `data/site.yaml` | menu, closing line and footer, per language |
| `data/kit.yaml`, `static/kit` | the kit: list and files |
| `data/wall.yaml` | photos on the wall |
| `static/feed.xml` | the Atom feed; edit it directly, Hugo doesn't build it |
| `layouts`, `assets/style.css` | templates and style |

## Add a language

English is the reference. Anything not translated yet falls back to it, so a
language can go live with one page and grow.

1. Add its code to `languages` in `hugo.toml` (the order is the switcher's).
2. Add a block for it in `data/site.yaml`: at least `locale`, `flag` and `name`.
   Missing menu or footer strings show in English.
3. Copy the pages you translate from `content/en` to `content/<lang>`, same file
   names, and give each its own `url`: `/<lang>.html` for the manifesto,
   `/<page>-<lang>.html` for the others (`/kit-de.html`).
4. Optional: add `<lang>:` entries in `data/kit.yaml` and `data/wall.yaml`.
   Without them, those pages show the English captions.

The language switcher and `hreflang` tags follow by themselves: a flag link
while there are two languages, a list that opens under the menu from three on. The build stops if
a folder in `content/` is missing from `hugo.toml`.

## Rules for the site

It runs no scripts, sets no cookies and loads nothing from anyone else.
`scripts/check.py` enforces this on every pull request.

## Licence

Nobody owns the sign or the words.

- **Content** (`content/`, `data/`, `static/`: texts, sign, posters, stickers):
  [CC0 1.0](LICENSE-CONTENT). Copy it, change it, print it, sell it. No credit needed.
- **Code** (everything else): [MIT](LICENSE).
