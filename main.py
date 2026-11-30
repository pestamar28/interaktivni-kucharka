"""
Hlavní vstupní bod konzolové aplikace Interaktivní kuchařka.
Propojuje modely (suroviny, recepty) a logiku filtrování (Lednice).
"""

from models.suroviny import Maso, Priloha, Koreni, Omacka
from models.recept import Recept
from engine.lednice import Lednice


def vytvor_ukazkove_recepty():
    """Vytvoří sadu ukázkových receptů pro testování aplikace."""
    r1 = Recept(
        nazev="Kuřecí na kari s rýží",
        maso=Maso("kuřecí", 20),
        priloha=Priloha("rýže", True),
        koreni=Koreni("kari", 2),
        omacka=Omacka("smetanová", "smetanový"),
        postup=[
            "Kuřecí maso nakrájej na kostičky, osol a opepři.",
            "Uvař rýži v osolené vodě podle návodu.",
            "Na pánvi orestuj maso dozlatova, přidej kari a zalij smetanovou omáčkou.",
            "Krátce provař a podávej s rýží.",
        ],
        xp_odmena=50,
    )

    r2 = Recept(
        nazev="Hovězí guláš s těstovinami",
        maso=Maso("hovězí", 60),
        priloha=Priloha("těstoviny", False),
        koreni=Koreni("sladká paprika", 1),
        omacka=Omacka("vývar", "vývarový"),
        postup=[
            "Hovězí maso nakrájej na kostky a orestuj na cibuli.",
            "Vmíchej sladkou papriku, zalij vývarem a duste doměkka.",
            "Uvař těstoviny a podávej s gulášem.",
        ],
        xp_odmena=75,
    )

    r3 = Recept(
        nazev="Kuřecí nudličky s těstovinami",
        maso=Maso("kuřecí", 15),
        priloha=Priloha("těstoviny", False),
        koreni=Koreni("bylinky", 1),
        omacka=Omacka("smetanová", "smetanový"),
        postup=[
            "Nakrájej kuřecí prsa na nudličky a orestuj.",
            "Uvař těstoviny na skus.",
            "Spoj maso, těstoviny i smetanovou omáčku a prohřej.",
        ],
        xp_odmena=45,
    )

    r4 = Recept(
        nazev="Vepřové na sójové omáčce s rýží",
        maso=Maso("vepřové", 25),
        priloha=Priloha("rýže", True),
        koreni=Koreni("zázvor", 3),
        omacka=Omacka("sójová", "sójový"),
        postup=[
            "Vepřové maso nakrájej na plátky a orestuj se zázvorem.",
            "Přilij sójovou omáčku a krátce povař.",
            "Podávej s vařenou rýží.",
        ],
        xp_odmena=55,
    )

    return [r1, r2, r3, r4]


def vyber_a_zobraz_recept(recepty):
    """Nechá uživatele vybrat recept podle čísla ze seznamu a vypíše jeho detail."""
    if not recepty:
        return

    volba = input("\nZadej číslo receptu pro zobrazení postupu (nebo Enter pro zpět): ").strip()
    if not volba:
        return

    try:
        index = int(volba) - 1
    except ValueError:
        print("Zadej prosím platné celé číslo.")
        return

    if 0 <= index < len(recepty):
        recepty[index].vypis_recept()
    else:
        print("Takové číslo receptu v seznamu není.")


def filtrovat_podle_lednice(lednice):
    """Provede postupné filtrování receptů podle zadaných surovin."""
    print("\n--- CO MÁŠ V LEDNICI? (nebo stiskni Enter pro přeskočení filtru) ---")
    maso = input("Maso (např. kuřecí, hovězí, vepřové): ")
    priloha = input("Příloha (např. rýže, těstoviny): ")
    dochuceni = input("Koření nebo omáčka (např. kari, smetanová, sójová): ")

    kandidati = lednice.filtruj_podle_masa(maso)
    kandidati = lednice.filtruj_podle_prilohy(priloha, zdroje=kandidati)
    kandidati = lednice.filtruj_podle_dochuceni(dochuceni, zdroje=kandidati)

    if lednice.vypis_seznam(kandidati):
        vyber_a_zobraz_recept(kandidati)


def zobraz_vsechny_recepty(lednice):
    """Vypíše všechny recepty v lednici a umožní otevřít detail."""
    if lednice.vypis_seznam():
        vyber_a_zobraz_recept(lednice.recepty)


def hlavni_menu():
    """Hlavní smyčka konzolového menu."""
    lednice = Lednice(vytvor_ukazkove_recepty())

    while True:
        print("\n=== INTERAKTIVNÍ KUCHAŘKA ===")
        print(f"Receptů v lednici: {lednice.pocet_receptu()}")
        print("1. Najít recept podle surovin v lednici")
        print("2. Zobrazit všechny recepty")
        print("0. Konec")

        volba = input("Vyber možnost: ").strip()


        if volba == "1":
            filtrovat_podle_lednice(lednice)
        elif volba == "2":
            zobraz_vsechny_recepty(lednice)
        elif volba == "0":
            print("Dobrou chuť a zase někdy!")
            break
        else:
            print("Neplatná volba, zkus to znovu.")


if __name__ == "__main__":
    hlavni_menu()