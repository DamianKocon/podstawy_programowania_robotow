print("=== AUTOMATYCZNY SKANER BAGAŻY NA LOTNISKU ===")
print("Wprowadzaj wagi walizek [kg]. Wpisz -1, aby zakończyć odprawę.\n")

# ==============================================================================
# CZĘŚĆ 1: WAŻENIE BAGAŻY W PĘTLI WHILE
# ==============================================================================
walizki = []

while True:
    waga = int(input("Podaj wagę walizki [kg] (-1 kończy): "))
    
    if waga == -1:
        break
        
    walizki.append(waga)

print("\n" + "=" * 50)
print(f"Surowe odczyty z taśmy bagażowej: {walizki}")
print("=" * 50)


# ==============================================================================
# CZĘŚĆ 2: KOREKTA WAGI I CZYSZCZENIE PUSTYCH PRZEJAZDÓW
# ==============================================================================
# 1. Tarowanie pierwszego pomiaru (indeks 0)
if len(walizki) > 0:
    walizki[0] = 15

# 2. Zliczanie pustych przejazdów (0 kg)
puste_przejazdy = walizki.count(0)
print(f"Wykryto pustych przejazdów taśmy (0 kg): {puste_przejazdy}")

# 3. Usuwanie wszystkich zer za pomocą pętli while
while 0 in walizki:
    walizki.remove(0)

# 4. Sortowanie rosnące
walizki.sort()
print(f"Oczyszczona i posortowana lista bagaży: {walizki}")


# ==============================================================================
# CZĘŚĆ 3: RAPORT ZAŁADUNKOWY I DECYZJA ODPRAWY
# ==============================================================================
liczba_walizek = len(walizki)
laczna_waga = sum(walizki)
najciezsza = max(walizki)
najlzejsza = min(walizki)
srednia_waga = laczna_waga / liczba_walizek

print("\n--- RAPORT OBCIĄŻENIA LUKU BAGAŻOWEGO ---")
print(f"Zatwierdzone walizki:  {liczba_walizek} szt.")
print(f"Łączna waga ładunku:   {laczna_waga} kg")
print(f"Najcięższa walizka:    {najciezsza} kg")
print(f"Najlżejsza walizka:    {najlzejsza} kg")
print(f"Średnia waga bagażu:   {srednia_waga:.1f} kg")

print("\n--- DECYZJA ODPRAWY BAGAŻOWEJ ---")
liczba_nadbagazy = 0

for waga in walizki:
    if waga > 23:
        print(f"Waga {waga:2d} kg -> [NADBAGAŻ - WYMAGANA DOPŁATA]")
        liczba_nadbagazy += 1
    elif waga >= 10:
        print(f"Waga {waga:2d} kg -> [BAGAŻ REJESTROWANY - OK]")
    else:
        print(f"Waga {waga:2d} kg -> [BAGAŻ PODRĘCZNY - DO KABINY]")

print(f"\nLiczba walizek wymagających dopłaty za nadbagaż: {liczba_nadbagazy}")
