# Maestro Livio — sito hub

Sito statico che presenta le app didattiche pubblicate su
`https://maestrolivio.github.io` e rimanda alle repository originali su
`https://github.com/MaestroLivio`.

## Le PWA ospitate

| App | URL pubblico | Repository |
| --- | --- | --- |
| Sillabe in Gioco | <https://maestrolivio.github.io/SillabeInGioco/> | <https://github.com/MaestroLivio/SillabeInGioco> |
| Semantica in Gioco | <https://maestrolivio.github.io/SemanticaInGioco/> | <https://github.com/MaestroLivio/SemanticaInGioco> |
| RitmoLab | <https://maestrolivio.github.io/RitmoLab/> | <https://github.com/MaestroLivio/RitmoLab> |
| Il colpo d'occhio — Subitizing | <https://maestrolivio.github.io/subitizing/> | <https://github.com/MaestroLivio/subitizing> |
| CubiLab 3D | <https://maestrolivio.github.io/CubiLab/> | <https://github.com/MaestroLivio/CubiLab> |
| CAA Writer | <https://maestrolivio.github.io/CAAWriter/> | <https://github.com/MaestroLivio/caa-writer> |

Le descrizioni, i numeri e le funzionalità pubblicati nel sito sono adattati
dalle repository e dai contenuti dei sei progetti. La sezione «Altri progetti»
presenta invece Lumeria ed ElephantCoding, che non sono pubblicati come PWA ma
come applicazioni desktop o progetti in sviluppo. Di CAA Writer il sito presenta
la versione web: l'app desktop Tauri aggiunge libreria dei materiali, ricerca
offline ed esportazioni.

## Struttura

```text
.
├── index.html                  # pagina unica
├── 404.html                    # pagina di errore di GitHub Pages
├── manifest.webmanifest        # manifest del sito hub
├── sw.js                       # service worker del sito hub
├── robots.txt
├── sitemap.xml
├── assets/
│   ├── styles.css
│   ├── app.js
│   ├── favicon.svg
│   ├── icons/                  # icone del sito hub
│   └── apps/
│       ├── sillabe/            # icona + anteprima
│       ├── semantica/          # icona + anteprima
│       ├── ritmolab/           # icona + anteprima
│       ├── subitizing/         # icona + anteprima
│       ├── cubilab/            # icona + anteprima
│       └── caawriter/          # icona + anteprima
└── .github/workflows/pages.yml # pubblicazione su GitHub Pages
```

Non ci sono build, framework o dipendenze: il sito è HTML, CSS e JavaScript
statici. Non usa font esterni, cookie, analytics o richieste a servizi di terze
parti.

## Anteprima locale

Il service worker richiede `http://` o `https://`, non `file://`:

```bash
python3 -m http.server 8000
```

Poi apri <http://localhost:8000>.

## Pubblicazione

Il repository deve chiamarsi `maestrolivio.github.io` (repo speciale di GitHub
Pages per l'account `MaestroLivio`). Il workflow incluso pubblica il contenuto
della radice a ogni push su `main`.

1. Crea il repository `MaestroLivio/maestrolivio.github.io`.
2. Carica questi file su `main`.
3. In **Settings → Pages** scegli **GitHub Actions** come sorgente.
4. Esegui il workflow **Pubblica il sito** (parte anche al primo push).

In alternativa, senza workflow, puoi pubblicare dalla radice con
**Settings → Pages → Deploy from a branch → main / (root)**.

### Aggiornare il service worker

Quando cambi CSS, immagini o JavaScript, incrementa `CACHE` in `sw.js`
(per esempio da `maestro-livio-hub-v1` a `maestro-livio-hub-v2`). Le
navigazioni sono sempre prese dalla rete, quindi la home resta aggiornata; il
cambio di versione elimina le risorse statiche vecchie.

## Crediti delle immagini

- Icone delle app: tratte dalle rispettive PWA pubblicate.
- `assets/apps/sillabe/preview.jpg`: derivata da
  `build/screenshots/01-home.png` della repository SillabeInGioco
  (progetto CC BY 4.0).
- `assets/apps/ritmolab/preview.jpg`: derivata da
  `screenshots/01_ritmolab_main.png` della repository RitmoLab
  (progetto CC BY 4.0).
- `assets/apps/semantica/preview.jpg`: catturata dalla PWA pubblicata di
  Semantica in Gioco. L'app usa pittogrammi ARASAAC (CC BY-NC-SA 4.0).
- `assets/apps/subitizing/icon.png`: icona della PWA `subitizing`.
- `assets/apps/subitizing/preview.jpg`: catturata dalla PWA pubblicata de
  «Il colpo d'occhio — Subitizing 0–100». La repository non include un file di
  licenza; la musica dei video è di Kevin MacLeod (CC BY 4.0).
- `assets/apps/cubilab/icon.png` e `assets/apps/cubilab/preview.jpg`: icona
  della PWA e schermata catturata da <https://maestrolivio.github.io/CubiLab/>.
- `assets/apps/caawriter/icon.png` e `assets/apps/caawriter/preview.jpg`: icona
  della PWA e schermata catturata da
  <https://maestrolivio.github.io/CAAWriter/>. I pittogrammi ARASAAC sono di
  Sergio Palao per il Governo d'Aragona (CC BY-NC-SA 4.0).

Nomi, contenuti e licenze delle app appartengono ai rispettivi progetti.
