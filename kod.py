import pandas as pd

dane = {
    "postac": [
        "Rycerz A", "Rycerz B", "Rycerz C",
        "Mag A", "Mag B", "Mag C",
        "Lucznik A", "Lucznik B", "Lucznik C"
    ],
    "klasa": [
        "Wojownik", "Wojownik", "Wojownik",
        "Mag", "Mag", "Mag",
        "Lucznik", "Lucznik", "Lucznik"
    ],
    "atak": [70, 75, 65, 95, 100, 90, 85, 82, 88],
    "obrona": [90, 85, 95, 35, 30, 40, 50, 55, 45],
    "wygrane": [6, 7, 5, 8, 7, 6, 7, 6, 8]
}

df = pd.DataFrame(dane)

print(df)
# Zadanie 1 - nazwy postaci
print(df["postac"])
# Zadanie 2 - sredni atak
print(df["atak"].mean())
# Zadanie 3 - najwyzsze wygrane
print(df["wygrane"].max())
# wynmik zadania 4 - 86.66666666666667
# Zadanie 5 - postacie z min. 7 wygranymi
print(df[df["wygrane"] > 6])
# Zadanie 6 - sortowanie wedlug ataku max->min
print(df.sort_values("atak", ascending=False))
# Zadanie 7 - grupowanie postaci
print(df.groupby("klasa")["atak"].mean().sort_values())
# Zadanie 8 - zmiana danych
df.loc[df["postac"] == "Mag B", "atak"] = 90
print(df[df["klasa"] == "Mag"]["atak"].mean())