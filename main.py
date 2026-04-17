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
    SEED_RANDOM,
    SETUP_ORE_GIORNO,
)
from processo import (
    confronto_scenari,
    genera_quantita_lotto_kg,
    chiedi_lotto_personalizzato,
    stampa_lotto,
)
from stampa import separatore, riga_kv


def giorni_settimana_str(giorni: set[int]) -> str:
    mappa = {1: "Lun", 2: "Mar", 3: "Mer", 4: "Gio", 5: "Ven", 6: "Sab", 7: "Dom"}
    return ", ".join(mappa[g] for g in sorted(giorni))


if __name__ == "__main__":
    separatore("PW VALLE DEL SINNI")
    print("PW Valle del Sinni - configurazione prodotti/scenari")
    print("Assunzioni: 1 team (lavoro sequenziale sui 3 output) -> totale da simulazione a giorni (vincoli + residui)")
    print(f"Giorno lavorativo: {ORE_TURNO} ore | Setup giornaliero: {SETUP_ORE_GIORNO} ore")
    print(
        f"Scenario meccanizzato: +50% produttività (fattore {FATTORE_MECCANIZZAZIONE}) "
        f"MA mezzo disponibile solo: {giorni_settimana_str(GIORNI_MEZZO_DISPONIBILE)}"
    )
    print(
        f"Trade-off costi: manodopera {COSTO_MANODOPERA_ORA:.2f}€/h | "
        f"mezzo {COSTO_MEZZO_FISSO_GIORNO:.2f}€/giorno + {COSTO_MEZZO_VARIABILE_ORA:.2f}€/h"
    )

    separatore("CONFIGURAZIONE")
    for nome in PRODOTTI_ORDINE:
        prod_trad = PRODOTTI_BASE[nome]
        prod_mecc = prod_trad * FATTORE_MECCANIZZAZIONE
        riga_kv(f"{nome}:", f"trad={prod_trad:.1f} kg/ora | mecc={prod_mecc:.1f} kg/ora (solo giorni mezzo)")

    random.seed(SEED_RANDOM)

    lotto_default = genera_quantita_lotto_kg()
    stampa_lotto(lotto_default)
    confronto_scenari(lotto_default)

    lotto_custom = chiedi_lotto_personalizzato(lotto_default)
    if lotto_custom is not None:
        separatore("LOTTO PERSONALIZZATO")
        stampa_lotto(lotto_custom)
        confronto_scenari(lotto_custom)