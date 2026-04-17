from config import ORE_TURNO

def ore_in_giorni(ore_totali: float) -> tuple[int, float]:
    """
    Converte ore operative in (giorni lavorativi da ORE_TURNO, ore residue).
    """
    giorni = int(ore_totali // ORE_TURNO)
    ore_residue = ore_totali - giorni * ORE_TURNO
    return giorni, ore_residue


def formatta_tempo(ore_totali: float) -> str:
    """Ritorna una stringa leggibile: 'X ore (≈ Y gg + Z ore)'."""
    giorni, ore_res = ore_in_giorni(ore_totali)
    return f"{ore_totali:.1f} ore (≈ {giorni} gg + {ore_res:.1f} ore)"