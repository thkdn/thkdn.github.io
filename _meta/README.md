# thkdn.github.io

Minimal static GitHub Pages site (`Noctis Dark` / `Paper Light`, zero external URLs).

## Structure

- `index.html` — Landing page at `https://thkdn.github.io/` with the `slop` button and two empty HTML button placeholders.
- `slop/index.html` — Category index at `https://thkdn.github.io/slop/` presenting hyperlinks to standalone HTML files in `slop/`.
- `.nojekyll` — Disables Jekyll processing so standalone HTML files are served verbatim.
- `_meta/scripts/rebuild_slop_index.py` — Scans `slop/*.html` and refreshes the hyperlink list in `slop/index.html`.

## Adding New HTML Files

1. Copy the new standalone `.html` file into `slop/`.
2. Refresh `slop/index.html`:
   ```bash
   python3 _meta/scripts/rebuild_slop_index.py
   ```
3. Commit and push to `main`.
