# Changelog

Le novità di ogni versione, scritte per chi usa le skill. Formato [Keep a Changelog](https://keepachangelog.com/it/1.1.0/); numeri di versione e regole in [docs/rilasci.md](docs/rilasci.md).

## [Non rilasciato]

## [0.5.0] - 2026-11-30

### Aggiunto

- Bollettino con immagini: la nota può avere una sezione `## Immagini` (foto della location, logo di un club ospite…, di norma da `Altri documenti/` dell'evento). `rtit bollettino` le mette affiancate e centrate sotto l'invito, tutte alla stessa altezza (3,75 cm, o quella indicata con `| 5 cm`), e si ferma con un errore chiaro se un file manca, non è PNG, JPG, GIF o BMP, o se una riga della sezione non si riesce a leggere. Elenco con `-`, `*`, `+` o numerato; altezza in cm o mm. Anche `--json-contesto` accetta la lista `immagini`, con percorsi relativi al file JSON.
- Se le immagini non stanno affiancate nella colonna, si riducono tutte nella stessa proporzione: restano su una riga e il bollettino non passa a due pagine.
- Chi usa un modello della tavola (`bollettino.template`) aggiunge il paragrafo delle immagini (segnaposto in `rt-evento/references/formato-nota.md`); finché non c'è, il Word nasce senza immagini e l'esito lo segnala in `avvisi`.

### Cambiato

- Nuovo modello generico del bollettino, ispirato ai bollettini delle tavole: carattere Book Antiqua, colonna sinistra centrata con i due loghi uno sopra l'altro, data e numero sulla stessa riga, titolo grande, condizioni (aperta a, location, dress code, costo, link) in elenco puntato, riga "Link prenotazione" solo se c'è un link (altrimenti "scrivendo al Presidente o al Segretario"), punto finale aggiunto solo se manca, posto per le immagini. I segnaposto sono gli stessi: i modelli delle tavole non cambiano.
- `intestazione.loghi`: il primo logo va sotto (stemma), il secondo sopra (logo Round Table).
- Archivio condiviso: `Loghi e modelli` esce da `Documenti legali/` e va nella radice, accanto alla nuova cartella `Soci e contatti` (elenco soci e contatti: dati personali, solo direttivo). In `Documenti legali/` restano Statuto e regolamenti, Fiscale e PEC, Banca. Nuova chiave del profilo `archivio.cartelle_generali`; `rtit archivio struttura --applica` crea le due cartelle nella radice.
- `rtit archivio struttura` e `rtit archivio verifica` segnalano le cartelle generali rimaste dentro `Documenti legali/` (`da_spostare`, `cartelle_da_spostare`) invece di crearne un doppione vuoto, e avvisano se il profilo elenca ancora una cartella generale fra `cartelle_legali` (in quel caso non la ricreano dentro `Documenti legali/`); non spostano nulla da sole.

### Da fare dopo l'aggiornamento

- Se l'archivio della tavola ha `Documenti legali/Loghi e modelli`, spostala nella radice (e crea `Soci e contatti` se serve), poi aggiorna nel profilo `bollettino.template`, `intestazione.loghi` e `archivio.cartelle_legali`. Se nel profilo `cartelle_legali` elenca ancora `Loghi e modelli`, toglila: le skill la ignorano e lo segnalano in `avvisi`.

## [0.4.0] - 2026-10-10

### Cambiato

- Le skill passano da 13 a 6, senza perdere contenuti: `rt-primi-passi` (profilo **e** archivio condiviso), `rt-cosa-fare`, `rt-presidente` (adempimenti **e** direttivo: convocazioni, verbali, registro delle decisioni, verbale di elezione), `rt-evento` (data e calendario, nota evento e pack, bollettino, App RTIT), `rt-comunicazione` (social e stampa, logo e grafiche, crescita e reclutamento), `rt-conoscenza`. Ogni `SKILL.md` resta un indice breve; le procedure lunghe stanno nei `references/` (per esempio `rt-evento/references/bollettino.md`, `rt-presidente/references/direttivo.md`, `rt-comunicazione/references/logo.md`).
- `rtit profilo verifica` cita i nuovi nomi delle skill.

### Rimosso

- Le skill `rt-archivio`, `rt-direttivo`, `rt-bollettino`, `rt-calendario`, `rt-app-rtit`, `rt-logo` e `rt-crescita`: i loro contenuti sono nelle sei skill qui sopra.

### Da fare dopo l'aggiornamento

- Reinstalla il plugin (o ricarica `rtit-skills.zip`): le vecchie skill spariscono da sole.
- ChatGPT e Gem di Gemini: sostituisci le `SKILL.md` incollate nelle istruzioni con le nuove e ricarica i file `references/` delle sei skill.

## [0.3.0] - 2026-10-07

### Aggiunto

- Plugin per Antigravity CLI (`agy`), il nuovo nome di Gemini CLI: si installa con `agy plugin install`.

### Cambiato

- Il connettore ai dati dell'App si chiama ora "App Round Table Italia" (prima `round-table-italia`). In Claude Code compare come `plugin:rtit:App Round Table Italia`. In Codex resta `round-table-italia`, perché lì il nome non può avere spazi.

### Rimosso

- Estensione per il vecchio Gemini CLI (`gemini-extension.json`): `agy` non la legge.

### Da fare dopo l'aggiornamento

- Se usavi l'estensione di Gemini CLI, installa il plugin con `agy plugin install`.
- Se avevi dato permessi permanenti agli strumenti del vecchio connettore `round-table-italia`, Claude te li chiederà di nuovo: il nome degli strumenti è cambiato.

## [0.2.2] - 2026-10-07

### Cambiato

- Il plugin si presenta con il nome "Round Table Italia AI Skills" (prima compariva la sigla `rtit`).
- Il plugin porta con sé il logo di Round Table Italia, per la scheda nella directory dei plugin.

### Corretto

- `rtit --version` mostrava ancora 0.2.0 dopo l'aggiornamento alla 0.2.1: ora la versione della CLI segue quella del rilascio.

## [0.2.1] - 2026-10-07

### Aggiunto

- Regole di rilascio in `docs/rilasci.md`: versioni, rami, changelog, procedura.

## [0.2.0] - 2026-10-07

### Aggiunto

- Nuova skill `rt-direttivo`: convocazioni, ordini del giorno e verbali, con le regole dello Statuto.
- Statuto Nazionale integrale e sintesi dell'Annuario 2025-2026 (regolamenti, mansionari, cerimoniale) in `rt-conoscenza`.
- Calcolo delle quote nazionali, con listino ed esenzioni (`rt-presidente`).
- Nuovi riferimenti per il Presidente: tesoreria, zona, passaggio di consegne, modelli di documenti.
- Plugin Codex, oltre al plugin Claude e all'estensione Gemini CLI.

### Cambiato

- Tutte le skill sono state verificate sullo Statuto: scadenze, adempimenti, ammissione dei soci, presenze, cariche del direttivo. Dove Manuale o Annuario dicono altro, vale lo Statuto.
- Relazione morale: non oltre il 60° giorno prima dell'AGM (prima: "entro 60 giorni dall'AGM").
- Anno sociale: dal giorno dopo l'AGM al giorno dell'AGM successivo.
- Comunicazione (`rt-comunicazione`): riferimenti divisi in quattro file; locandina insieme all'evento; post entro 24-48 ore; comunicato stampa prima e dopo l'evento; Corrispondente e P.R.O. sono figure diverse.
- Logo (`rt-logo`): pin e coin secondo lo Statuto; patrocinio di un evento internazionale chiesto al Comitato Nazionale.
- Glossario completato con Statuto, Annuario e definizioni d'uso.
- Il rilascio è un solo file, `rtit-skills.zip`: in Claude si carica come plugin e installa tutte le skill insieme.

### Rimosso

- Skill `rt-tablerworld` e comandi `rtit tablerworld`: gli eventi si caricano su Tabler World dal portale.
- Pacchetti separati per singola skill, per GPT personalizzati e per Gem.

### Da fare dopo l'aggiornamento

- Se usavi `rtit tablerworld` o la variabile `TABLERWORLD_API_TOKEN`, non servono più: puoi rimuovere il token.
- Se avevi caricato le skill una per una in Claude, rimuovile e carica il plugin `rtit-skills.zip`.
