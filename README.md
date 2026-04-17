# PW Valle del Sinni Python — Brandi Felice (Matricola n. 0312300288)

Project Work (Tema 1: La digitalizzazione dell’impresa)  
Traccia 15: sviluppo di un codice Python per simulare un processo produttivo nel settore primario.  
Titolo: **Digitalizzazione e pianificazione nel settore agricolo: simulazione di un processo multi-output in Basilicata**

Questo progetto simula i **tempi di raccolta** di tre prodotti tipici lucani, confrontando due modi di lavorare:
- **Tradizionale / manuale**
- **Meccanizzato / ottimizzato** (produttività maggiore, ma con vincoli e costi)

L’idea è rendere il processo **misurabile**, più facile da **pianificare** e da **confrontare** in base a tempi e trade-off.
---

## Aggiornamenti (versione finale)

Rispetto alla prima versione, il modello è stato migliorato per includere:

- **Vincolo di capacità giornaliera** (giorno lavorativo = `ORE_TURNO` con tempo di setup `SETUP_ORE_GIORNO`)
- **Simulazione giorno-per-giorno con residui/backlog**: se il lavoro non finisce, prosegue nei giorni successivi
- **Disponibilità del mezzo solo alcuni giorni** (`GIORNI_MEZZO_DISPONIBILE = Lun, Mer, Ven`) con **fallback manuale** quando non disponibile
- **Trade-off economico**: oltre ai tempi, vengono stimati i costi (manodopera + costi fissi/variabili del mezzo)

---
---

## Cosa fa il programma

- Simula la raccolta di 3 output (multi-output) con un unico team che lavora in sequenza
- Esegue una **simulazione giorno-per-giorno** con limite di capacità giornaliera
- Gestisce il caso in cui il lavoro **non venga completato in giornata** (residui/backlog e prosecuzione nei giorni successivi)
- Confronta **manuale vs meccanizzato** mostrando:
  - giorni necessari
  - ore lavorate (e conversione in giorni + ore)
  - costo stimato
- Permette anche un **lotto personalizzato** inserendo i kg da tastiera (INVIO = valori di default)

---

## Prodotti (output)

- Olio EVO Lauria (Terre di Fiumicello)
- Peperone di Senise IGP
- Fagiolo di Sarconi IGP

Unità di misura nella simulazione: **kg**.

---

## Ipotesi usate (aggiornate) e motivazione

1. **Stesso team di lavoro per tutti i prodotti (lavoro in sequenza)**  
   Motivo: semplifica il modello e rende il confronto chiaro.  
   Conseguenza: il completamento può richiedere più giorni e dipende dalla capacità giornaliera.

2. **Giorno lavorativo fisso: 8 ore** (`ORE_TURNO = 8`)  
   Motivo: regola semplice e realistica per esprimere risultati in “giorni lavorativi + ore”.

3. **Capacità giornaliera e tempo di setup** (`SETUP_ORE_GIORNO = 0.5`)  
   Motivo: ogni giorno non è 100% produttivo (preparazione, piccoli spostamenti, pause brevi).  
   Quindi le ore effettive di lavoro sono `ORE_TURNO - SETUP_ORE_GIORNO`.

4. **Backlog/residui**  
   Motivo: se una lavorazione non viene completata entro la giornata, i kg rimanenti vengono accumulati e lavorati nei giorni successivi.

5. **Scenario meccanizzato: +50% produttività** (`FATTORE_MECCANIZZAZIONE = 1.5`)  
   Motivo: rappresenta una **meccanizzazione leggera + migliore organizzazione**  
   (strumenti più efficienti, meno tempi morti, logistica migliore).  
   Nota: l’aumento si applica solo quando il mezzo è disponibile.

6. **Disponibilità del mezzo solo alcuni giorni (trade-off temporale)**  
   Il mezzo è disponibile solo in alcuni giorni della settimana lavorativa: **Lun, Mer, Ven** (`GIORNI_MEZZO_DISPONIBILE = {1,3,5}`).  
   Se il mezzo non è disponibile, la raccolta prosegue **manuale** (non ci si può fermare).

7. **Trade-off economico: tempo vs costi**  
   Oltre ai tempi, il modello stima un costo indicativo:
   - manodopera (€/h)
   - mezzo (costo fisso €/giorno + costo variabile €/h quando utilizzato)  
   Questo evita che il meccanizzato risulti sempre “migliore” in assoluto: può ridurre giorni/ore ma costare di più.

8. **Lotto di esempio casuale ma ripetibile (seed)** (`SEED_RANDOM`)  
   Motivo: ottenere sempre gli stessi numeri durante test e stesura del report.

---

## Struttura del progetto

Cartella principale: **`pw-valle-del-sinni`**

```text
pw-valle-del-sinni/
├─ main.py       # avvio del programma (stampa e flusso principale)
├─ config.py     # costanti e configurazione (prodotti, vincoli, costi, seed, ecc.)
├─ processo.py   # logica della simulazione giorno-per-giorno + confronto scenari
├─ tempi.py      # conversione/format tempi (ore -> giorni+ore)
├─ stampa.py     # funzioni di stampa in console (output ordinato)
└─ README.md     # questo file

## Requisiti

- Python 3.x (consigliato **3.10+**)
- Nessuna libreria esterna (solo **standard library**)

---

## Come eseguire (Windows)

Apri un terminale nella cartella del progetto ed esegui:

```bash
py main.py
```
