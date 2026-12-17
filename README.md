# Skärgårdsbröllop

Bröllopsguidens destinationssajt för bröllop i Sveriges skärgårdar: lokaler, hotell, båtar och leverantörer på en karta.

Live: https://6602malle-bot.github.io/skargardsbrollop/

## Innehåll
- `index.html` – startsidan (byggs, redigera inte direkt).
- `plats/<id>/`, `skargard/<id>/` – en indexerbar sida per plats och per skärgård.
- `src/index.html` – källan, samma sida som artefakten i Claude (där finns admin).
- `pub/places.json` – platserna. `pub/map.json` – den ritade kartan som används i artefakten.
- `vendor/` – Leaflet 1.9.4 och Leaflet.markercluster 1.5.3 (BSD-2 / MIT).
- `tools/build.py` – bygger sajten, sitemap, robots och delningsbild.
- `tools/sync.py` – lägger in ändringar från artefaktens databas i `pub/places.json`.

## Uppdatera
1. Ändra platser i artefaktens admin och tryck **Synka nu**.
2. Be Claude synka: databasen exporteras till `db.json`, sedan
   `python3 tools/sync.py db.json && python3 tools/build.py`, commit och push.

Kartdata: © OpenStreetMap-bidragsgivare (Git-versionen), Natural Earth (artefakten).
