# Abondireços

Official website and language resources for **Abondireços**, known in English as the **Abondireshos language**.

## Website

- `index.html` — English homepage
- `grammar.html` — English grammar reference
- `dict.html` — searchable dictionary interface

## Dictionary workflow

Edit `dict.txt` using one entry per line:

```text
word English translation
```

The first letter determines the lexical category:

| Initial | Category |
|---|---|
| a | Content word |
| e | Function word |
| i | Numeral word |
| o | Name word |
| u | Emotive word |
| y | Structural word |

When `dict.txt` is updated, GitHub Actions runs `scripts/build_dict.py` and commits the generated `dict.json`.

To build locally:

```bash
python scripts/build_dict.py
```

The dictionary page fetches `dict.json`, so it should be served through GitHub Pages or another web server rather than opened directly as a local file.
