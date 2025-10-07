def valido_pozitiv(x: float) -> bool:
    return x > 0

def llogarit_bmi(pesha_kg: float, gjatesia_m: float) -> float:
    if not (valido_pozitiv(pesha_kg) and valido_pozitiv(gjatesia_m)):
        return -1
    return pesha_kg / (gjatesia_m ** 2)

def kategorizo_bmi(bmi: float) -> str:

    if bmi < 18.5:
        return "Nen peshe"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Mbi peshe"
    else:
        return "Obez"

if __name__ == "__main__":
    try:
        pesha = float(input("Pesha (kg): "))
        gjatesia = float(input("Gjatesia (m): "))
        bmi = llogarit_bmi(pesha, gjatesia)
        if bmi == -1:
            print("Gabim")
        else:
            etiketa = kategorizo_bmi(bmi)
            print(f"BMI: {bmi:.2f} - {etiketa}")
    except ValueError:
        print("Gabim")
