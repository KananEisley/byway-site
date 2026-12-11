# byway-site

KananEisley's website, served by GitHub Pages (`CNAME`; the old
kananeisley.github.io/byway-site addresses forward there). Plain HTML and CSS,
no scripts:

- `index.html`: KananEisley's home page, a card for each app.
- `style.css` for the app pages, `doc.css` for privacy and help pages, `images/`
  for the app icons (256 px).
- `lens/`, `scanner/`, `homeschool/` (Homeschool Made Easy), `rory-bears/`, `civil-war/` (Civil War: Blue and Grey): each app's page, with its privacy policy
  (`privacy/`) and help (`support/`), linked from the App Store.
- `homeschool/states/`: what each state's homeschool law asks, in plain words, and how Homeschool Made Easy keeps it (a hub and a page per state; each checked against the statute, with the date it was checked; update the date when a page is checked again). Written by `tools/homeschool-states.py` (`python3 tools/homeschool-states.py homeschool/states`): change the facts there, not in the HTML.
- `rory-babies/`, `rory-nutcrackers/`: forward to `rory-bears/`; both games became part
  of Rory Bears 2.0 (December 2026) and were never released on their own.
- `byway/`: the Byway browser's page (the browser keeps its name until its own
  rename).
- `registry.json`: the signed registry of site names. Published automatically by the
  registry server; don't edit by hand (browsers verify its signatures and refuse
  changes).
- `updates/`: signed browser updates (later).
