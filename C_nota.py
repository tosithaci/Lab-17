def ne_interval_0_10(v: float) -> bool:
    return 0 <= v <= 10

def pesho_notat(p1: float, p2: float, provim: float) -> float:
    """
   MOS VIDHNI DETYREN E FATOSIT.
    """
    if not (ne_interval_0_10(p1) and ne_interval_0_10(p2) and ne_interval_0_10(provim)):
        return -1
    return p1 * 0.3 + p2 * 0.3 + provim * 0.4

def etiketa(mes: float) -> str:
    if mes < 5:
        return "Dobet"
    elif mes < 7:
        return "Mjaftueshem"
    elif mes < 9:
        return "Mire"
    else:
        return "Shkelqyeshem"

def nota_finale(p1: float, p2: float, provim: float) -> tuple:
    mes = pesho_notat(p1, p2, provim)
    if mes == -1:
        return -1
    mes_rounded = round(mes, 2)
    return (mes_rounded, etiketa(mes_rounded))

if __name__ == "__main__":
    try:
        p1 = float(input("p1: "))
        p2 = float(input("p2: "))
        provim = float(input("provim: "))
        rezultati = nota_finale(p1, p2, provim)
        if rezultati == -1:
            print("Gabim")
        else:
            mes, etik = rezultati
            print(f"Mes: {mes:.2f} | Etiketa: {etik}")
    except ValueError:
        print("Gabim")
