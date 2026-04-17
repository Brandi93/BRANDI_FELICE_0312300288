from enum import Enum

ORE_TURNO = 8  # ore lavorative al giorno

class Scenario(Enum):
    TRADIZIONALE = "tradizionale/manuale"
    MECCANIZZATO = "meccanizzata/ottimizzata"

# Produttività base (scenario tradizionale/manuale) in kg/ora
PRODOTTI_BASE = {
    "Olio EVO Lauria (Terre di Fiumicello)": 30.0,
    "Peperoni di Senise IGP": 15.0,
    "Fagioli di Sarconi IGP": 10.0,
}

# Ordine fisso di lavorazione (stesso team, lavoro sequenziale)
PRODOTTI_ORDINE = [
    "Olio EVO Lauria (Terre di Fiumicello)",
    "Peperoni di Senise IGP",
    "Fagioli di Sarconi IGP",
]

# Scenario meccanizzato/ottimizzato: +50% produttività media (ipotesi semplificativa)
FATTORE_MECCANIZZAZIONE = 1.5

# Seed fisso: lotto ripetibile (utile per report e debugging)
SEED_RANDOM = 42

# Tempo "non produttivo" ogni giorno (preparazione/spostamenti/pausa breve)
SETUP_ORE_GIORNO = 0.5

# Disponibilità del mezzo meccanico: solo alcuni giorni della settimana lavorativa
# 1=Lun, 2=Mar, 3=Mer, 4=Gio, 5=Ven, 6=Sab, 7=Dom
# Se il mezzo NON è disponibile, si lavora manuale (la raccolta non si può fermare).
GIORNI_MEZZO_DISPONIBILE = {1, 3, 5}  # Lun, Mer, Ven

# Costi: trade-off economico (numeri indicativi)
COSTO_MANODOPERA_ORA = 15.0       # €/h (costo medio squadra)
COSTO_MEZZO_FISSO_GIORNO = 180.0  # €/giorno (noleggio/ammortamento mezzo)
COSTO_MEZZO_VARIABILE_ORA = 10.0  # €/h (carburante/manutenzione)
