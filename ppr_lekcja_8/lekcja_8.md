# Funkcje, parametry i modularność kodu

## Nowe elementy języka

* słowo kluczowe `def nazwa_funkcji():` i wcięcia (blok kodu)
* definiowanie i wywoływanie funkcji
* parametry funkcji (zmienne w nagłówku definicji funkcji)
* argumenty funkcji (konkretne wartości podane przy wywołaniu funkcji)
* zwracanie wyników (`return`) vs wypisywanie (`print`)
* refactoring kodu

## Inteligentna siłownia

Uruchom poniższy kod w edytorze Thonny.

```python
print("=== INTELIGENTNA SIŁOWNIA ===")
print("Analiza parametrów fizycznych i wydatku energetycznego zawodnika\n")

# ==============================================================================
# KROK 1: DEFINICJA FUNKCJI OBLICZAJĄCEJ WSKAŹNIK BMI
# Wzór na BMI: waga / (wzrost ** 2)
# ZADANIE 1A: Uzupełnij nagłówek funkcji 'oblicz_bmi' przyjmującej 'waga_kg' oraz 'wzrost_m'
# ZADANIE 1B: Zwróć zaokrąglony wynik za pomocą słowa kluczowego return
# ==============================================================================
def oblicz_bmi(<uzupelnij>, <uzupelnij>):
    bmi = waga_kg / (wzrost_m ** 2)
    <uzupelnij> round(bmi, 1)


# ==============================================================================
# KROK 2: DEFINICJA FUNKCJI LICZĄCEJ SPALONE KALORIE
# ZADANIE 2: Napisz od zera funkcję 'oblicz_kalorie(czas_minut, spalanie_na_minute)'
# Funkcja ma pomnożyć czas przez spalanie na minutę i zwrócić (return) wynik.
# ==============================================================================
<uzupelnij>




# ==============================================================================
# KROK 3: GŁÓWNY PROGRAM - WYWOŁANIE FUNKCJI I DECYZJA TRENERSKA
# ==============================================================================
waga = float(input("Podaj masę ciała zawodnika [kg]: "))
wzrost = float(input("Podaj wzrost zawodnika [m] (np. 1.78): "))
czas_biegu = int(input("Podaj czas treningu biegowego [min]: "))

# ZADANIE 3A: Wywołaj funkcję oblicz_bmi dla zmiennych 'waga' i 'wzrost'
wynik_bmi = oblicz_bmi(<uzupelnij>, <uzupelnij>)

# ZADANIE 3B: Wywołaj funkcję oblicz_kalorie dla 'czas_biegu' oraz stawki 11 kcal/min
spalone_kcal = oblicz_kalorie(<uzupelnij>, 11)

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
```

## System monitoringu treningu siłowego

Uruchom poniższy kod w edytorze Thonny.

```python
print("=== SYSTEM MONITORINGU TRENINGU SIŁOWEGO ===")
print("Ocena wytrzymałości mięśniowej na podstawie wykonanych serii\n")

# ==============================================================================
# KROK 1: DEFINICJA FUNKCJI ANALIZUJĄCEJ LISTĘ POWTÓRZEŃ
# Funkcja przyjmuje listę 'lista_powtorzen', oblicza sumę oraz średnią,
# a następnie zwraca (return) łączną liczbę punktów (1 powtórzenie = 10 pkt).
#
# ZADANIE 1A: Uzupełnij parametr funkcji 'ocen_trening'
# ZADANIE 1B: Użyj funkcji sum() oraz len() na przekazanej liście
# ZADANIE 1C: Zwróć zmienną 'punkty' za pomocą return
# ==============================================================================
def ocen_trening(<uzupelnij>):
    suma_powtorzen = sum(<uzupelnij>)
    srednia_na_serie = suma_powtorzen / len(<uzupelnij>)
    najlepsza_seria = max(<uzupelnij>)
    
    print(f"   -> Łącznie wykonano: {suma_powtorzen} powtórzeń")
    print(f"   -> Średnia na serię:  {srednia_na_serie:.1f} powt.")
    print(f"   -> Rekordowa seria:   {najlepsza_seria} powt.")
    
    punkty = suma_powtorzen * 10
    <uzupelnij> punkty


# ==============================================================================
# KROK 2: GŁÓWNY PROGRAM - TESTOWANIE FUNKCJI NA DWÓCH RÓŻNYCH ĆWICZENIACH
# ==============================================================================
serie_pompki = [20, 18, 15, 14, 12]
serie_przysiady = [25, 25, 22, 20]

print("--- ANALIZA ĆWICZENIA 1: POMPKI ---")
# ZADANIE 2A: Wywołaj funkcję 'ocen_trening' dla listy 'serie_pompki'
punkty_pompki = ocen_trening(<uzupelnij>)

print("\n--- ANALIZA ĆWICZENIA 2: PRZYSIADY ---")
# ZADANIE 2B: Wywołaj funkcję 'ocen_trening' dla listy 'serie_przysiady'
punkty_przysiady = ocen_trening(<uzupelnij>)

# ==============================================================================
# KROK 3: ZBIORCZY WYNIK CAŁEGO TRENINGU (wykorzystanie wartości z return)
# ZADANIE 3: Zsumuj punkty zwrócone przez oba wywołania funkcji
# ==============================================================================
calkowity_wynik = <uzupelnij> + <uzupelnij>

print("\n" + "=" * 50)
print(f"ŁĄCZNY WYNIK CAŁEJ SESJI TRENINGOWEJ: {calkowity_wynik} PKT")
print("=" * 50)
```
