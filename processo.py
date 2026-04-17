import random

from config import (
    COSTO_MANODOPERA_ORA,
    COSTO_MEZZO_FISSO_GIORNO,
    COSTO_MEZZO_VARIABILE_ORA,
    FATTORE_MECCANIZZAZIONE,
    GIORNI_MEZZO_DISPONIBILE,
    ORE_TURNO,
    PRODOTTI_BASE,
    PRODOTTI_ORDINE,
    Scenario,
    SETUP_ORE_GIORNO,
)
from stampa import separatore, riga_kv
from tempi import formatta_tempo


def genera_quantita_lotto_kg() -> dict[str, float]:
    """
    Genera quantità casuali (kg) per ciascun prodotto.
    Range scelti solo come ipotesi iniziale e modificabili.
    """
    return {
        "Olio EVO Lauria (Terre di Fiumicello)": random.uniform(800, 2000),
        "Peperoni di Senise IGP": random.uniform(300, 1200),
        "Fagioli di Sarconi IGP": random.uniform(200, 900),
    }


def stampa_lotto(lotto: dict[str, float]) -> None:
    """Stampa il lotto in kg (ordine fisso)."""
    separatore("LOTTO (kg)")
    for nome in PRODOTTI_ORDINE:
        riga_kv(f"{nome}:", f"{lotto[nome]:.0f} kg")


def chiedi_lotto_personalizzato(lotto_default: dict[str, float]) -> dict[str, float] | None:
    """
    Modalità didattica: l'utente può inserire un lotto personalizzato.
    INVIO = usa valore di default.
    """
    risposta = input("\nVuoi calcolare il TUO lotto inserendo i kg? (s/n): ").strip().lower()
    if risposta not in ("s", "si", "y", "yes"):
        print("Ok, non vuoi calcolarlo: grazie comunque.")
        return None

    lotto_personalizzato: dict[str, float] = {}
    print("\nInserisci i kg per ciascun prodotto (INVIO = valore di default):")

    for nome in PRODOTTI_ORDINE:
        default_kg = lotto_default[nome]
        while True:
            testo = input(f"- {nome} [default {default_kg:.0f} kg]: ").strip()
            if testo == "":
                lotto_personalizzato[nome] = default_kg
                break
            try:
                valore = float(testo.replace(",", "."))
                if valore <= 0:
                    print("  Valore non valido: inserisci un numero > 0.")
                    continue
                lotto_personalizzato[nome] = valore
                break
            except ValueError:
                print("  Valore non valido: inserisci un numero (es. 1200 oppure 1200.5).")

    return lotto_personalizzato


def simula_a_giorni(lotto: dict[str, float], scenario: Scenario) -> dict:
    """
    Simulazione giorno-per-giorno con:
    - capacità giornaliera: ORE_TURNO - SETUP_ORE_GIORNO
    - backlog: residui che proseguono nei giorni successivi
    - mezzo disponibile solo alcuni giorni (fallback manuale se non disponibile)
    - trade-off costi: manuale vs meccanizzato (costo fisso + variabile mezzo)
    """

    residuo = {nome: float(lotto[nome]) for nome in PRODOTTI_ORDINE}

    giorni = 0
    ore_totali_lavorate = 0.0
    costo_totale = 0.0

    MAX_GIORNI = 365

    while any(q > 1e-9 for q in residuo.values()):
        giorni += 1
        if giorni > MAX_GIORNI:
            raise RuntimeError("Simulazione interrotta: troppi giorni (controlla parametri).")

        ore_disponibili = max(0.0, ORE_TURNO - SETUP_ORE_GIORNO)

        # giorno settimana simulato (1..7 ciclico)
        giorno_settimana = ((giorni - 1) % 7) + 1
        mezzo_disponibile_oggi = (giorno_settimana in GIORNI_MEZZO_DISPONIBILE)

        # costo fisso mezzo SOLO se scenario meccanizzato e mezzo disponibile
        if scenario == Scenario.MECCANIZZATO and mezzo_disponibile_oggi:
            costo_totale += COSTO_MEZZO_FISSO_GIORNO

        # stesso team, lavoro sequenziale sui prodotti
        for nome in PRODOTTI_ORDINE:
            if ore_disponibili <= 1e-9:
                break
            if residuo[nome] <= 1e-9:
                continue

            prod_trad = PRODOTTI_BASE[nome]

            # se il mezzo non è disponibile -> si lavora manuale (fallback)
            if scenario == Scenario.MECCANIZZATO and mezzo_disponibile_oggi:
                produttivita = prod_trad * FATTORE_MECCANIZZAZIONE
            else:
                produttivita = prod_trad

            kg_fattibili = produttivita * ore_disponibili
            kg_lavorati = min(residuo[nome], kg_fattibili)
            ore_usate = kg_lavorati / produttivita

            residuo[nome] -= kg_lavorati
            ore_disponibili -= ore_usate

            ore_totali_lavorate += ore_usate

            # costi: manodopera sempre
            costo_totale += ore_usate * COSTO_MANODOPERA_ORA

            # costo variabile mezzo solo quando mezzo usato davvero
            if scenario == Scenario.MECCANIZZATO and mezzo_disponibile_oggi:
                costo_totale += ore_usate * COSTO_MEZZO_VARIABILE_ORA

    return {
        "giorni": giorni,
        "ore_totali": ore_totali_lavorate,
        "costo_totale": costo_totale,
    }


def confronto_scenari(lotto: dict[str, float]) -> None:
    separatore("SIMULAZIONE A GIORNI (vincoli + backlog + trade-off)")

    ris_trad = simula_a_giorni(lotto, Scenario.TRADIZIONALE)
    ris_mecc = simula_a_giorni(lotto, Scenario.MECCANIZZATO)

    separatore("RISULTATI - MANUALE")
    riga_kv("Giorni necessari:", f"{ris_trad['giorni']} gg")
    riga_kv("Ore lavorate:", formatta_tempo(ris_trad["ore_totali"]))
    riga_kv("Costo stimato:", f"{ris_trad['costo_totale']:.2f} €")

    separatore("RISULTATI - MECCANIZZATO")
    riga_kv("Giorni necessari:", f"{ris_mecc['giorni']} gg")
    riga_kv("Ore lavorate:", formatta_tempo(ris_mecc["ore_totali"]))
    riga_kv("Costo stimato:", f"{ris_mecc['costo_totale']:.2f} €")

    separatore("CONFRONTO (TRADE-OFF)")
    diff_giorni = ris_trad["giorni"] - ris_mecc["giorni"]
    diff_ore = ris_trad["ore_totali"] - ris_mecc["ore_totali"]
    diff_costo = ris_mecc["costo_totale"] - ris_trad["costo_totale"]

    riga_kv("Differenza giorni (manuale - mecc):", f"{diff_giorni} gg")
    riga_kv("Differenza ore (manuale - mecc):", f"{diff_ore:.1f} h")
    riga_kv("Differenza costo (mecc - manuale):", f"{diff_costo:.2f} €")

    print(
        "Da notare: il meccanizzato non è sempre migliore in assoluto: "
        "riduce spesso giorni/ore, ma può costare di più e dipende dalla disponibilità del mezzo."
    )
    separatore()