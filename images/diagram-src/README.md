# Diagram sources (Design Documentation)

Figures 1 and 3–7 are drawn from Python specs (`fig1.py` … `fig6.py`) by `cd.py`,
which lays the class boxes out in HTML and draws the connectors from their real positions.
Figures 2 and 8 are Mermaid files in `mmd/`.

| Script | Output |
|---|---|
| `fig1.py` | `architecture/system-architecture.png` (Figure 1) |
| `fig2.py` | `class-diagram/client-battle.png` (Figure 3) |
| `fig3.py` | `class-diagram/client-arcade.png` (Figure 4) |
| `fig4.py` | `class-diagram/client-app.png` (Figure 5) |
| `fig5.py` | `class-diagram/backend.png` (Figure 6) |
| `fig6.py` | `class-diagram/er-diagram.png` (Figure 7) |
| `mmd/screen-flow.mmd` | `class-diagram/screen-flow.png` (Figure 2) |
| `mmd/online-battle-sequence.mmd` | `class-diagram/online-battle-sequence.png` (Figure 8) |

```sh
pip install playwright && python -m playwright install chromium
python fig2.py                      # writes out/client-battle.png (and the .html)
npx -p @mermaid-js/mermaid-cli mmdc -i mmd/screen-flow.mmd -o screen-flow.png -s 2 -b white -w 2400 -C mmd/font.css
```
