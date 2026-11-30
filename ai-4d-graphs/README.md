# AI Models in 4-D  (pre.strulovitz.org/ai-4d-graphs/ - www is the Moodle site since 2026-11-28)

Built 2026-11-30 for Nir. A separate page, not part of AI Panorama.

- `tools/fetch_artificial_analysis.py`: reads artificialanalysis.ai/models in headless Chrome.
  It keeps only the models in ALL THREE headline charts (Intelligence, Time per Task, Cost per Task),
  using exact numbers from the page's own data and colours from the bars. No AI model, $0.
  It self-checks the bar order and STOPS, publishing nothing, if the site changed.
- `tools/update-and-publish.sh`: Nir's desktop icon "AI Models in 4-D — Update and Publish".
  It runs: pull, fetch, commit ONLY `site/data/latest.json`, push, then checks the live site.
- `site/`: the page (screen + VR), served via the link `exports/ai-4d-graphs -> ../ai-4d-graphs/site`
  (made by hosting/bin/sites-on, like Second Opinion). `lib/fourd.js` and `vendor/` are copies
  from AI Panorama.
- Pages = `PAGES` in the fetcher: page 1 is the 3 charts combined, and each next page adds one 4th measurement.
  To add a page, add one line there. `graphs.js` knows nothing about specific models or measurements.
- Nir's rules for this page: no scrolling (pages flip with buttons), colours must follow the source
  site, and no price-snapshot history mixed in.
