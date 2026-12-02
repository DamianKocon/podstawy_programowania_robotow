print("=== SYSTEM MONITORINGU TRENINGU SIŁOWEGO ===")
print("Ocena wytrzymałości mięśniowej na podstawie wykonanych serii\n")

# ==============================================================================
# KROK 1: DEFINICJA FUNKCJI ANALIZUJĄCEJ LISTĘ POWTÓRZEŃ
# ==============================================================================
def ocen_trening(lista_powtorzen):
    suma_powtorzen = sum(lista_powtorzen)
    srednia_na_serie = suma_powtorzen / len(lista_powtorzen)
    najlepsza_seria = max(lista_powtorzen)
    
    print(f"   -> Łącznie wykonano: {suma_powtorzen} powtórzeń")
    print(f"   -> Średnia na serię:  {srednia_na_serie:.1f} powt.")
    print(f"   -> Rekordowa seria:   {najlepsza_seria} powt.")
    
    punkty = suma_powtorzen * 10
    return punkty


# ==============================================================================
# KROK 2: GŁÓWNY PROGRAM - TESTOWANIE FUNKCJI NA DWÓCH RÓŻNYCH ĆWICZENIACH
# ==============================================================================
serie_pompki = [20, 18, 15, 14, 12]
serie_przysiady = [25, 25, 22, 20]

print("--- ANALIZA ĆWICZENIA 1: POMPKI ---")
punkty_pompki = ocen_trening(serie_pompki)

print("\n--- ANALIZA ĆWICZENIA 2: PRZYSIADY ---")
punkty_przysiady = ocen_trening(serie_przysiady)

# ==============================================================================
# KROK 3: ZBIORCZY WYNIK CAŁEGO TRENINGU
# ==============================================================================
calkowity_wynik = punkty_pompki + punkty_przysiady

print("\n" + "=" * 50)
print(f"ŁĄCZNY WYNIK CAŁEJ SESJI TRENINGOWEJ: {calkowity_wynik} PKT")
print("=" * 50)
