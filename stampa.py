def separatore(titolo: str = "", larghezza: int = 70) -> None:
    """Stampa una riga separatrice, opzionalmente con un titolo centrato."""
    if titolo:
        testo = f" {titolo} "
        print(testo.center(larghezza, "="))
    else:
        print("=" * larghezza)


def riga_kv(label: str, value: str, larghezza_label: int = 40) -> None:
    """Stampa una riga chiave/valore allineata (più leggibile)."""
    print(f"{label:<{larghezza_label}} {value}")