# Maestro Livio — sito hub

Sito statico che presenta le app didattiche pubblicate su
`https://maestrolivio.github.io` e rimanda alle repository originali su
`https://github.com/MaestroLivio`.

> [!WARNING]
> **Le applicazioni sono in sviluppo iniziale.** Puoi scaricarle e usarle a
> tuo rischio: alcune funzioni possono cambiare o non funzionare ancora come
> previsto. Lo stesso avviso è ripetuto sul sito, nella sezione dei download.

## Le app ospitate

| App | URL pubblico | Repository |
| --- | --- | --- |
| Sillabe in Gioco | <https://maestrolivio.github.io/SillabeInGioco/> | <https://github.com/MaestroLivio/SillabeInGioco> |
| Semantica in Gioco | <https://maestrolivio.github.io/SemanticaInGioco/> | <https://github.com/MaestroLivio/SemanticaInGioco> |
| RitmoLab | <https://maestrolivio.github.io/RitmoLab/> | <https://github.com/MaestroLivio/RitmoLab> |
| Il colpo d'occhio — Subitizing | <https://maestrolivio.github.io/subitizing/> | <https://github.com/MaestroLivio/subitizing> |
| CubiLab 3D | <https://maestrolivio.github.io/CubiLab/> | <https://github.com/MaestroLivio/CubiLab> |
| CAA Writer | <https://maestrolivio.github.io/CAAWriter/> | <https://github.com/MaestroLivio/caa-writer> |
| ElephantCoding | <https://maestrolivio.github.io/ElephantCoding/> | <https://github.com/MaestroLivio/ElephantCoding> |

Le descrizioni, i numeri e le funzionalità pubblicati nel sito sono adattati
dalle repository e dai contenuti dei sette progetti. La sezione «Altri progetti»
presenta invece Lumeria, che non è pubblicato come PWA ma come applicazione
desktop in sviluppo. ElephantCoding è un gioco 3D in Godot: la build web è
online su GitHub Pages, mentre le versioni desktop e Android si scaricano dalle
release. Di CAA Writer il sito propone l'app desktop per Windows e macOS: la
versione web e la PWA sono solo dimostrative e non sostituiscono l'app
installata.

## Struttura

```text
.
├── index.html                  # home in italiano (lingua predefinita)
├── en/
│   └── index.html              # home in inglese
├── app/                        # schede delle app in italiano
│   ├── sillabe.html
│   ├── semantica.html
│   ├── ritmolab.html
│   ├── subitizing.html
│   ├── cubilab.html
│   ├── caawriter.html
│   └── elephantcoding.html
├── en/app/                     # schede delle app in inglese
├── 404.html                    # pagina di errore di GitHub Pages
├── manifest.webmanifest        # manifest del sito hub
├── sw.js                       # service worker del sito hub
├── robots.txt
├── sitemap.xml
├── assets/
│   ├── styles.css              # stile di base
│   ├── motion.css              # animazioni e dettagli giocosi
│   ├── app.js                  # reveal, download per sistema, lingua, coriandoli
│   ├── favicon.svg
│   ├── icons/                  # icone del sito hub
│   └── apps/                   # icone e anteprime delle sette app
├── tools/                      # generatore dei file HTML (non pubblicato)
│   ├── content_apps.py
│   ├── content_ui.py
│   ├── content_releases.py     # sceglie i pacchetti da releases.json
│   ├── releases.json           # ultime release, generato e committato
│   ├── sync_releases.py        # aggiorna releases.json dalla API GitHub
│   ├── templates.py
│   └── build_site.py
└── .github/workflows/pages.yml # pubblicazione su GitHub Pages
```

Non ci sono build, framework o dipendenze a runtime: il sito pubblicato è HTML,
CSS e JavaScript statici. Non usa font esterni, cookie, analytics o richieste a
servizi di terze parti.

## Lingua

La home italiana è la pagina predefinita. Uno script nell'`<head>` sceglie la
lingua in questo ordine:

1. `?lang=it` o `?lang=en` nell'indirizzo (viene memorizzato);
2. la scelta fatta con il pulsante IT/EN (salvata in `localStorage`);
3. la prima lingua del sistema: se inizia con `it` si resta in italiano,
   altrimenti si passa a `/en/`.

I crawler non vengono reindirizzati. Le pagine hanno collegamenti
`hreflang` e il `sitemap.xml` dichiara le alternative italiane e inglesi.

## Generare le pagine

Le pagine bilingui sono generate da un'unica sorgente Python, così i due
linguaggi restano allineati. Dopo aver modificato i contenuti in `tools/`:

```bash
python3 tools/build_site.py
```

Lo script riscrive `index.html`, `en/index.html`, le dodici schede in `app/` e
`en/app/`, `sitemap.xml` e `404.html`. I file generati vanno committati: il
deploy non esegue Python.

## Download e release

Ogni scheda del sito propone un solo pulsante: lo script in `assets/app.js`
riconosce il sistema operativo del visitatore e punta il pulsante al pacchetto
giusto dell'ultima release. Un selettore («Mostra i download per») permette di
cambiare sistema a mano; la scelta resta in `localStorage` con la chiave
`ml-os`. Senza JavaScript il pulsante porta alla pagina della release, da cui si
scarica qualsiasi file.

I dati delle release stanno in `tools/releases.json`, committato: il sito
pubblicato non chiama la API GitHub e non fa richieste a servizi esterni. Per
aggiornarli dopo una nuova release:

```bash
python3 tools/sync_releases.py   # riscarica le ultime release nel JSON
python3 tools/build_site.py      # rigenera le pagine con i nuovi link
```

`sync_releases.py` legge `releases/latest` dei sette repository, sceglie i file
utili (installer, DMG, APK, ZIP ChromeOS, pacchetti Linux) e scarta checksum e
metadati. `content_releases.py` decide poi il pacchetto principale per sistema:
installer per Windows (anche ZIP contenenti l'installer), DMG per macOS
(Apple Silicon quando disponibile), APK firmato per Android. Se una lettura
delle release fallisce, il manifesto esistente non viene sovrascritto.

Casi particolari gestiti dal sito:

- Linux e iPhone/iPad non hanno build native: il pulsante apre la versione nel
  browser.
- Su Mac Intel l'app è disponibile solo se la release include un pacchetto
  `x64` (per ora Semantica in Gioco); altrimenti il sito lo dichiara.
- CAA Writer pubblica un APK Android firmato; l'app desktop su Windows e
  macOS resta la versione di riferimento.
- ElephantCoding pubblica un APK Android `debug`: è elencato come test, mentre
  la versione web si apre online e le build desktop hanno il pulsante
  principale.
- La versione web e la PWA di CAA Writer sono dimostrative: per usare l'app
  serve l'installazione desktop.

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
