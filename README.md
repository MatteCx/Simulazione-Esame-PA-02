# Programmazione Avanzata — Simulazione d'Esame Ex-Novo #02

## Rete di Brani Musicali e Generazione Playlist Ottima

**Durata consigliata**: 2 ore (120 minuti) — **Target di allenamento**: Parte 1 ≤ 60 min, Parte 2 ≤ 45 min, Test finale 15 min  
**Database**: `iTunes.sql` (schema `itunes`)  
**Compatibilità UI**: Flet `>= 1.0.4` (`ft.run(main)`, `ft.Button(content=...)`)  
**Nota di setup**: verifica credenziali e porta (`3306` in locale o `3309` in laboratorio) in `database/connector.cnf`.

---

## Descrizione del Database

Il database `itunes` contiene:
- `genre` (`id`, `name`)
- `artist` (`id`, `name`)
- `album` (`id`, `title`, `artist_id`)
- `track` (`id`, `name`, `album_id`, `media_type_id`, `genre_id`, `composer`, `milliseconds`, `bytes`, `unit_price`)
- `playlist` (`id`, `name`)
- `playlist_track` (`playlist_id`, `track_id`)

---

## Parte 1 (fino a 21 punti)

Si vuole realizzare un'applicazione Python (architettura MVC con interfaccia Flet già predisposta in `UI/view.py`) per analizzare le relazioni tra brani musicali di uno stesso genere.

### 1.1 Popolamento Iniziale e Costruzione del Grafo (`Crea Grafo`)
1. All'avvio dell'applicazione, popolare il menu a tendina **`Genere`** (`ddGenre`) con tutti i generi presenti nella tabella `genre`, ordinati alfabeticamente per `name`.
2. L'utente seleziona un **`Genere`** e inserisce una **`Durata Minima (secondi)`** (`d_min`, intero `>= 0`).
   - Se nessun genere è selezionato (`None`) oppure `d_min` è vuoto, non intero o `< 0`, mostrare un alert tramite `self._view.show_alert(...)` senza crash.
3. Alla pressione di **`Crea Grafo`**, costruire un **grafo semplice, NON orientato e pesato** (`nx.Graph`) così definito:
   - **Vertici**: tutti i brani (`Track`) appartenenti al genere selezionato con durata **`milliseconds >= d_min * 1000`**.
   - **Archi**: esiste un arco non orientato tra due brani distinti `t1` e `t2` presenti nel grafo se:
     1. appartengono ad **album diversi** (`t1.album_id <> t2.album_id`);
     2. compaiono insieme in **almeno 3 playlist distinte** (`COUNT(DISTINCT playlist_id) >= 3` nella tabella `playlist_track`).
   - **Peso dell'arco (`weight`)**: **differenza assoluta di durata in secondi** tra i due brani (`abs(t1.milliseconds - t2.milliseconds) / 1000.0`).
4. Stampare in `txt_result` (ripulita a ogni esecuzione):
   - Numero di vertici e numero di archi del grafo;
   - Numero totale di **componenti connesse** del grafo;
   - Dimensione della **componente connessa più grande**.
5. Abilitare tutti i controlli successivi (`ddTrack`, `btnAnalyze`, `txtMaxDuration`, `txtMaxPerAlbum`, `btnCreatePlaylist`) e popolare **`Brano`** (`ddTrack`) con tutti i brani del grafo, ordinati alfabeticamente per `name`.
   - *Attenzione*: ricreando il grafo con un altro genere o un altro `d_min`, ripulire sempre il grafo, `id_map`, le opzioni di `ddTrack` e resettare `ddTrack.value = None`.

### 1.2 Analisi Componente Connessa (`Analizza Componente`)
1. L'utente seleziona un **`Brano`** dal dropdown (se `None` → `show_alert`).
2. Alla pressione di **`Analizza Componente`**, pulire `txt_result` e visualizzare:
   - La **dimensione della componente connessa** a cui appartiene il brano selezionato;
   - La **durata complessiva** (in minuti, 2 decimali) di tutti i brani appartenenti a quella componente connessa;
   - Il numero e l'elenco completo dei **brani adiacenti (vicini diretti nel grafo)** al brano selezionato, ordinati per **peso (`weight`, Δ durata in secondi) crescente** e, a parità di peso, per **`name` crescente** (`name (Album ...) | Δ durata: ... s`).

---

## Parte 2 (fino a 30 punti)

### 2.1 Generazione Ricorsiva della Playlist Ottima (`Crea Playlist Ottima`)
1. L'utente seleziona/inserisce:
   - **`Brano`** dal dropdown (`ddTrack`, obbligatorio — dovrà essere **obbligatoriamente incluso** nella playlist!);
   - **`Durata Max Playlist (minuti)`** (`D_max`, numero reale `float > 0`);
   - **`Max Brani per Album (K_alb)`** (intero `>= 1`).
   - Validare tutti gli input tramite `self._view.show_alert(...)`.
2. Implementare un **algoritmo ricorsivo (backtracking)** che, considerando **esclusivamente i brani appartenenti alla componente connessa** del brano selezionato, determini un **sottoinsieme di brani** (contenente obbligatoriamente il brano selezionato) tale che:
   1. **Vincolo di budget**: la somma delle durate (in minuti) dei brani scelti è **`<= D_max`**;
   2. **Vincolo sugli album**: nella playlist possono comparire **al massimo `K_alb` brani provenienti dallo stesso `album_id`**.
3. **Funzione obiettivo**:
   - **Massimizzare il numero di brani** nella playlist;
   - **A parità di numero di brani**, **massimizzare la durata totale** della playlist.
4. **Output in UI**:
   - Se esiste una soluzione ammissibile: stampare il numero di brani selezionati, la durata totale (in minuti, 2 decimali) e l'elenco dei brani inclusi (`name | Album: ... | Durata: ... min`).
   - Se **non esiste alcuna playlist ammissibile** (es. già la durata del solo brano selezionato supera `D_max`): mostrare un messaggio esplicito in UI senza crash.
   - Eseguire ricerche successive con parametri diversi deve sempre produrre risultati coerenti (reset completo dello stato ottimo).

---

## Valori di Riferimento per Autoverifica (3 Checkpoint)

### Test 1 — Genere `Blues`, `d_min = 240` (secondi)
- **Grafo**: `42` nodi, `54` archi, `28` componenti connesse, dimensione componente più grande = `15`.
- **Analisi `Bell Bottom Blues`** (`album_id = 72`, durata `5.08 min`):
  - Dimensione componente connessa: `15` brani | Durata totale componente: `76.85 min`
  - Vicini diretti: `6`; primi 5 in ordine:
    1. `Layla` (Album 73) — `Δ durata: 19.36 s`
    2. `Lonely Stranger` (Album 73) — `Δ durata: 23.98 s`
    3. `Tears In Heaven` (Album 73) — `Δ durata: 30.02 s`
    4. `Rollin' And Tumblin'` (Album 73) — `Δ durata: 52.98 s`
    5. `Running On Faith` (Album 73) — `Δ durata: 74.24 s`
- **Parte 2 (da `Bell Bottom Blues`)**:
  - `D_max = 20.0`, `K_alb = 2` → **`4` brani**, durata totale **`20.00 min`** (`Bell Bottom Blues`, `Knockin On Heavens Door`, `Rollin' And Tumblin'`, `Running On Faith`).
  - `D_max = 25.0`, `K_alb = 3` → **`5` brani**, durata totale **`24.96 min`** (`Bell Bottom Blues`, `I Shot The Sheriff`, `Knockin On Heavens Door`, `Layla`, `Running On Faith`).
  - `D_max = 4.0`, `K_alb = 2` → **Nessuna playlist ammissibile** (verificare gestione pulita + reset dello stato!).

### Test 2 — Genere `Jazz`, `d_min = 240` (secondi)
- **Grafo**: `83` nodi, `156` archi, `59` componenti connesse, dimensione componente più grande = `25`.
- **Analisi `As We Sleep`** (`album_id = 38`, durata `5.28 min`):
  - Dimensione componente connessa: `25` brani | Durata totale componente: `131.98 min` | `13` vicini diretti.
- **Parte 2 (da `As We Sleep`)**:
  - `D_max = 20.0`, `K_alb = 2` → **`4` brani**, durata totale **`19.98 min`**.
  - `D_max = 25.0`, `K_alb = 3` → **`5` brani**, durata totale **`25.00 min`**.
