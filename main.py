"""
Hlavní spouštěcí soubor aplikace Interaktivní kuchařka.
Propojuje profil uživatele, správu receptů a ukládání stavu do JSON.
"""

# Importuji funkce pro ukládání z balíčku engine a datové třídy z balíčku models. Kód je tak přehledně oddělený.
from engine.storage import (
    nacti_profil,
    nacti_recepty,
    uloz_profil,
    uloz_recepty,
)
from models.recept import Recept
from models.suroviny import Koreni, Maso, Omacka, Priloha
from models.uzivatel import Uzivatel


def vytvor_vychozi_recepty():
    """Vrátí základní sadu receptů při prvním spuštění aplikace."""
    # Každý objekt Recept se skládá z dalších objektů
    # (Maso, Priloha, Koreni, Omacka) - nejedná se o obyčejný text.
    return [
        Recept(
            nazev="Kuřecí na kari s rýží",
            maso=Maso("kuřecí", 20),
            priloha=Priloha("rýže", True),
            koreni=Koreni("kari", 2),
            omacka=Omacka("smetanová", "smetanový"),
            postup=[
                "Nakrájej kuřecí maso na kostičky a osol.",
                "Uvař rýži doměkka.",
                "Orestuj maso, zasyp kari a zalij smetanovou omáčkou.",
            ],
            xp_odmena=60,
        ),
        Recept(
            nazev="Hovězí guláš s knedlíkem",
            maso=Maso("hovězí", 45),
            priloha=Priloha("houskový knedlík", True),
            koreni=Koreni("sladká paprika", 3),
            omacka=Omacka("gulášová", "cibulový"),
            postup=[
                "Osmaž cibuli dozlatova a přidej hovězí maso.",
                "Zasyp sladkou paprikou, podlij vývarem a dus doměkka.",
                "Podávej s nakrájeným houskovým knedlíkem.",
            ],
            xp_odmena=90,
        ),
        Recept(
            nazev="Vepřová panenka s pečenými bramborami",
            maso=Maso("vepřová panenka", 25),
            priloha=Priloha("pečené brambory", True),
            koreni=Koreni("rozmarýn", 1),
            omacka=Omacka("pepřová", "smetanový"),
            postup=[
                "Opeč panenku zprudka ze všech stran a nech dopéct.",
                "Upeč brambory s rozmarýnem dozlatova.",
                "Přelij pepřovou omáčkou a servíruj.",
            ],
            xp_odmena=75,
        ),
    ]


def vypis_recepty(recepty):
    """Vypíše očíslovaný seznam dostupných receptů."""
    print("\n=== DOSTUPNÉ RECEPTY ===")
    if not recepty:
        print("Kuchařka je zatím prázdná.")
        return

    # Přistupujeme k atributům vnořených objektů (recept.maso.nazev)
    for idx, recept in enumerate(recepty, start=1):
        print(
            f"{idx}. {recept.nazev} "
            f"[{recept.maso.nazev}, {recept.priloha.nazev}] "
            f"(+{recept.xp_odmena} XP)"
        )


def zobraz_detail_receptu(recepty):
    """Zobrazí suroviny a postup vybraného receptu."""
    vypis_recepty(recepty)
    if not recepty:
        return

    #  Kontrola, že uživatel zadal platné číslo
    volba = input("\nZadej číslo receptu pro detail: ").strip()
    if not volba.isdigit() or not (1 <= int(volba) <= len(recepty)):
        print("Neplatné číslo receptu.")
        return

    recept = recepty[int(volba) - 1]
    print(f"\n--- {recept.nazev.upper()} (+{recept.xp_odmena} XP) ---")
    print(f"Maso:    {recept.maso.nazev}")
    print(f"Příloha: {recept.priloha.nazev}")
    print(f"Koření:  {recept.koreni.nazev}")
    print(f"Omáčka:  {recept.omacka.nazev}")
    print("Postup přípravy:")
    for krok_cislo, krok in enumerate(recept.postup, start=1):
        print(f"  {krok_cislo}. {krok}")


def uvar_vybrany_recept(uzivatel, recepty):
    """Umožní hráči uvařit vybraný recept, přičte XP a uloží postup."""
    vypis_recepty(recepty)
    if not recepty:
        return

    volba = input("\nKterý recept chceš uvařit? (číslo): ").strip()
    if not volba.isdigit() or not (1 <= int(volba) <= len(recepty)):
        print("Neplatné číslo receptu.")
        return

    recept = recepty[int(volba) - 1]
    print(f"\nVaříš: {recept.nazev}...")
    for krok in recept.postup:
        print(f" -> {krok}")

    # Výpočet XP, level-up i zápis do historie
    # řeší samotná metoda objektu Uzivatel, main.py se o matematiku nestará.
    level_up = uzivatel.uvar_recept(recept)
    uloz_profil(uzivatel)

    print(f"\nHotovo! Získáváš +{recept.xp_odmena} XP.")
    if level_up:
        print(f"LEVEL UP! Nyní jsi na úrovni {uzivatel.uroven} ({uzivatel.titul()})!")


def pridej_novy_recept(recepty):
    """Vytvoří nový vlastní recept podle vstupu uživatele a uloží ho do JSON."""
    print("\n=== NOVÝ RECEPT ===")
    nazev = input("Název receptu: ").strip()
    if not nazev:
        print("Název receptu nesmí být prázdný.")
        return

    maso_nazev = input("Druh masa (např. kuřecí): ").strip() or "kuřecí"
    doba_text = input("Doba přípravy masa v minutách (výchozí 20): ").strip()
    doba = int(doba_text) if doba_text.isdigit() else 20

    priloha_nazev = input("Příloha (např. rýže): ").strip() or "rýže"
    koreni_nazev = input("Koření (např. kari): ").strip() or "sůl a pepř"
    omacka_nazev = input("Omáčka (např. smetanová): ").strip() or "výpek"

    krok = input("Stručný postup přípravy: ").strip() or "Vše připrav a podávej."
    xp_text = input("XP odměna za uvaření (výchozí 50): ").strip()
    xp_odmena = int(xp_text) if xp_text.isdigit() else 50

    novy = Recept(
        nazev=nazev,
        maso=Maso(maso_nazev, doba),
        priloha=Priloha(priloha_nazev, True),
        koreni=Koreni(koreni_nazev, 1),
        omacka=Omacka(omacka_nazev, "základní"),
        postup=[krok],
        xp_odmena=xp_odmena,
    )
    recepty.append(novy)
    # Nový recept se ihned zapíše do data/recepty.json
    uloz_recepty(recepty)
    print(f"Recept '{novy.nazev}' byl uložen do kuchařky!")


def main():
    # Načtení uloženého stavu z JSON souborů
    uzivatel = nacti_profil()
    recepty = nacti_recepty()

    # Pokud JSON s recepty ještě neexistuje, vytvoříme výchozí sadu
    if not recepty:
        recepty = vytvor_vychozi_recepty()
        uloz_recepty(recepty)

    print("==========================================")
    print("   VÍTEJ V INTERAKTIVNÍ KUCHAŘCE (OOP)    ")
    print("==========================================")
    print(f"Přihlášený kuchař: {uzivatel.jmeno} | Úroveň {uzivatel.uroven} ({uzivatel.xp} XP)")

    #  Program běží v nekonečném cyklu, dokud hráč nezvolí 0
    while True:
        print("\n--- HLAVNÍ MENU ---")
        print("1. Zobrazit seznam receptů")
        print("2. Zobrazit detail a postup receptu")
        print("3. Uvařit recept (+XP)")
        print("4. Přidat vlastní recept")
        print("5. Zobrazit profil kuchaře")
        print("6. Změnit jméno kuchaře")
        print("0. Uložit a ukončit")

        volba = input("\nVyber akci: ").strip()

        if volba == "1":
            vypis_recepty(recepty)
        elif volba == "2":
            zobraz_detail_receptu(recepty)
        elif volba == "3":
            uvar_vybrany_recept(uzivatel, recepty)
        elif volba == "4":
            pridej_novy_recept(recepty)
        elif volba == "5":
            uzivatel.vypis_profil()
        elif volba == "6":
            nove_jmeno = input("Zadej nové jméno kuchaře: ").strip()
            if nove_jmeno:
                uzivatel = Uzivatel(
                    jmeno=nove_jmeno,
                    xp=uzivatel.xp,
                    historie=uzivatel.historie,
                )
                uloz_profil(uzivatel)
                print(f"Jméno změněno na: {uzivatel.jmeno}")
        elif volba == "0":
            uloz_profil(uzivatel)
            uloz_recepty(recepty)
            print("Postup uložen. Na viděnou u plotny!")
            break
        else:
            print("Neplatná volba, zkus to znovu.")


# Spustí main() pouze tehdy, když je soubor spuštěn přímo (ne při importu)
if __name__ == "__main__":
    main()