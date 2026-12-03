# Schuster AFC Integrated Systems

The owner writes in Romanian. Answer in Romanian, briefly, in plain words.

## Files

- `inventar-av.html` is the source. It is the only file you edit.
- `python3 gen.py` builds `index.html` (the Firebase version) from it. Never edit `index.html` by hand; changes are lost on the next build. `gen.py` looks for exact fragments of the source (for example `<!--AXOUT-->`, `<main id="main">`), so if a change touches them the script stops with an error.
- `index.html` is served by GitHub Pages at https://schusterafc.github.io/app/.
- `yamaha.json` is the starter stock used by `gen.py`.
- A `SyntaxWarning` from `gen.py` is harmless.

## Rules

1. Edit `inventar-av.html`, run `python3 gen.py` after every change, then test.
2. Do not commit or push without the owner saying so. Commit only the files you changed (`inventar-av.html`, `index.html`), not `.DS_Store`.
3. `index.html` is connected to the real Firebase database (`afcapp-3baeb`). Never test saving or deleting there. Test with `inventar-av.html` opened directly: it runs in local mode and stores data in the browser's localStorage (keys like `av_tours`, `av_rental`, `av_members`, `av_clients`), so nothing real is touched. Seed test data in localStorage and set `avp_home` to `classic`.
4. Before starting work, run `git pull`. Work may also be done in a Claude chat session, and GitHub is the only link between the copies. Never work in both places at the same time.
5. After a change, say what you changed, what you checked, and what you could not check (real phone, real Firebase, real PDF viewers).
6. Product descriptions in the stock and products tables stay always visible. The owner asked for that; do not hide them.
7. Phone fixes go in CSS media queries only. Check that the desktop layout (about 1300 px wide) is unchanged.
8. Commit messages end with the attribution lines that the session instructions ask for.

## How the app works

- One HTML file with no framework. `draw()` redraws the whole page. Firestore `onSnapshot` triggers redraws, and `editingNow()` delays a redraw while a field inside `#tbl` has focus (`drawPend`, flushed 250 ms after `focusout`). In local mode, `upd` and `updTour` redraw immediately.
- Saving: `upd(id,k,v)` and `updTour(id,k,v)`. Fields save on `change` (Enter or leaving the field). In Firebase mode there is also an autosave about 900 ms after typing stops, which avoids the second save when the field is left.
- Text typed in "add row" fields is kept across redraws (`ADDSEL`, `addKeep`, `addBack`, `addDone`). If you add a new add-row, add its selector to `ADDSEL`.
- Clicking another field after typing must not lose the click: `draw()` restores focus using a path of child indexes (`pfPath`, `__pf`).
- `sure(btn,fn)` is the two-step delete. `notify` shows a message.
- The Invoice tab uses `invOpen` for the open event (not `openT`). `INVX` is set while `drawInvoice` runs.

## PDF exports

- Internal PDFs are built with pdf-lib (`loadPdfLib()`): Lists & Notes (`notesPdf`), Stock (`stockPdf`), Equipment & Team (`costsPdf`), Schedule (`schedulePdf`).
- They share one block of helpers (fonts, colours, `T/TR/TC`, `rect`, `wrap`, `table`, the header band, the event panel with the client name, page footers). The block is copied into each function, so a design change must be made in all four.
- The header can show who prepared the PDF (`byInject`, `window.__pdfBy`; people come from Offers, `offPers`). Every export dialog gets the "Prepared by" choice.
- Files are saved with `showSaveFilePicker`, falling back to `claude.use("downloads")`.
- `ioBtns()` styles all Export buttons the same way. Use it for any new export button; do not invent a new button style.

## Data model notes

- Tours: `nl` (lists), `nn` (notes), `pay`, `pay_equip`, `pay_team`, `pay_extra`, `tmx` (custom team positions), `conc[]` (schedule days; fields `k, tr, su, lt, rh`, where `rh:true` is Rehearsal and `rh:"rs"` is Rehearsal + Show), `ip`, `bm`, `pdby`, `ext[]`.
- Rental items: `cat, brand, nume, qty, pret, plist, ach, pct, len, spec, sub, ord`. `eff(r)` is the rental price per day.
- Admin is sebastian@schuster-av.com. Owner is alex@assembly.ro.
