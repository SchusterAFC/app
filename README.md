# Schuster AFC Integrated Systems

- `inventar-av.html` is the source file. Edit this one.
- `python3 gen.py` turns it into `index.html` (the Firebase version).
- `index.html` is what GitHub Pages serves: https://schusterafc.github.io/app/

Workflow: edit `inventar-av.html` → `python3 gen.py` → open `index.html` in the browser → `git add -A && git commit && git push`.

`yamaha.json` is the starter stock data used by `gen.py`.
