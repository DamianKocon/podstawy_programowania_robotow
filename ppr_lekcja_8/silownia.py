print("=== INTELIGENTNA SIŁOWNIA ===")
print("Analiza parametrów fizycznych i wydatku energetycznego zawodnika\n")

# ==============================================================================
# KROK 1: DEFINICJA FUNKCJI OBLICZAJĄCEJ WSKAŹNIK BMI
# ==============================================================================
def oblicz_bmi(waga_kg, wzrost_m):
    bmi = waga_kg / (wzrost_m ** 2)
    return round(bmi, 1)


# ==============================================================================
# KROK 2: DEFINICJA FUNKCJI LICZĄCEJ SPALONE KALORIE
# ==============================================================================
def oblicz_kalorie(czas_minut, spalanie_na_minute):
    wynik = czas_minut * spalanie_na_minute
    return wynik


# ==============================================================================
# KROK 3: GŁÓWNY PROGRAM - WYWOŁANIE FUNKCJI I DECYZJA TRENERSKA
# ==============================================================================
waga = float(input("Podaj masę ciała zawodnika [kg]: "))
wzrost = float(input("Podaj wzrost zawodnika [m] (np. 1.78): "))
czas_biegu = int(input("Podaj czas treningu biegowego [min]: "))

wynik_bmi = oblicz_bmi(waga, wzrost)
spalone_kcal = oblicz_kalorie(czas_biegu, 11)

print("\n" + "=" * 50)
print(f"Twoje obliczone BMI:        {wynik_bmi}")
print(f"Spalone kalorie na bieżni:  {spalone_kcal} kcal")
print("=" * 50)

if wynik_bmi < 18.5:
    print("Zalecenie: Plan na budowę masy mięśniowej + nadwyżka kaloryczna.")
elif wynik_bmi <= 24.9:
    print("Zalecenie: Waga optymalna! Plan zrównoważony (siła + wytrzymałość).")
else:
    print("Zalecenie: Plan redukcyjny + trening interwałowy cardio.")
