"""
Modul lednice.py obsahuje třídu Lednice, která spravuje kolekci receptů
a umožňuje jejich filtrování podle dostupných surovin (maso, příloha,
koření či omáčka) i vyhledávání podle názvu.
"""
# Samostatný modul pro evidenci a kontrolu dostupných surovin v lednici.
from models.recept import Recept


class Lednice:
    """Správce receptů a vyhledávání podle obsahu lednice."""

    def __init__(self, recepty=None):
        # list(recepty) udělá kopii, aby se nezměnil cizí seznam mimo třídu
        if recepty is None:
            self.recepty = []
        else:
            self.recepty = list(recepty)

    def pridej_recept(self, recept):
        """Přidá jeden objekt třídy Recept do lednice."""
        self.recepty.append(recept)

    def pocet_receptu(self):
        """Vrátí celkový počet uložených receptů."""
        return len(self.recepty)

    def filtruj_podle_masa(self, hledane_maso, zdroje=None):
        """Vrátí seznam receptů obsahujících zadané maso."""
        zdroj = self.recepty if zdroje is None else zdroje
        if not hledane_maso or not hledane_maso.strip():
            return list(zdroj)
        return [r for r in zdroj if r.ma_maso(hledane_maso)]

    def filtruj_podle_prilohy(self, hledana_priloha, zdroje=None):
        """Vrátí seznam receptů obsahujících zadanou přílohu."""
        zdroj = self.recepty if zdroje is None else zdroje
        if not hledana_priloha or not hledana_priloha.strip():
            return list(zdroj)
        return [r for r in zdroj if r.ma_prilohu(hledana_priloha)]


    def filtruj_podle_dochuceni(self, hledane_dochuceni, zdroje=None):
        """Vrátí seznam receptů obsahujících zadané koření nebo omáčku."""
        zdroj = self.recepty if zdroje is None else zdroje
        if not hledane_dochuceni or not hledane_dochuceni.strip():
            return list(zdroj)
        return [r for r in zdroj if r.ma_dochuceni(hledane_dochuceni)]

    def najdi_podle_nazvu(self, dotaz):
        """Vrátí recepty, jejichž název obsahuje zadaný text (bez ohledu na velikost písmen)."""
        cisty = dotaz.strip().lower()
        if not cisty:
            return []
        return [r for r in self.recepty if cisty in r.nazev.lower()]

    def vypis_seznam(self, seznam=None):
        """Vypíše očíslovaný přehled receptů. Vrátí True, pokud je alespoň jeden."""
        cil = self.recepty if seznam is None else seznam
        if not cil:
            print("\nŽádný odpovídající recept nebyl nalezen.")
            return False

        print(f"\nNalezené recepty ({len(cil)}):")
        for i, recept in enumerate(cil, start=1):
            print(f"  {i}. {recept}")
        return True

if __name__ == "__main__":
    from models.suroviny import Maso, Priloha, Koreni, Omacka

    r1 = Recept(
        nazev="Kuřecí na kari s rýží",
        maso=Maso("kuřecí", 20),
        priloha=Priloha("rýže", True),
        koreni=Koreni("kari", 2),
        omacka=Omacka("smetanová", "smetanový"),
        postup=["Nakrájej maso.", "Uvař rýži.", "Orestuj a zalij omáčkou."],
        xp_odmena=50,
    )

    r2 = Recept(
        nazev="Hovězí guláš s těstovinami",
        maso=Maso("hovězí", 60),
        priloha=Priloha("těstoviny", False),
        koreni=Koreni("sladká paprika", 1),
        omacka=Omacka("masový vývar", "vývarový"),
        postup=["Orestuj hovězí.", "Přidej papriku a vývar.", "Podávej s těstovinami."],
        xp_odmena=75,
    )

    r3 = Recept(
        nazev="Kuřecí nudličky s těstovinami",
        maso=Maso("kuřecí", 15),
        priloha=Priloha("těstoviny", False),
        koreni=Koreni("bylinky", 1),
        omacka=Omacka("smetanová", "smetanový"),
        postup=["Orestuj kuřecí.", "Uvař těstoviny.", "Spoj se smetanou."],
        xp_odmena=45,
    )

    lednice = Lednice([r1, r2, r3])
    print("Celkem receptů v lednici:", lednice.pocet_receptu())

    # Postupné zužování: maso -> příloha -> dochucení
    kandidati = lednice.filtruj_podle_masa("kuřecí")
    kandidati = lednice.filtruj_podle_prilohy("těstoviny", zdroje=kandidati)
    kandidati = lednice.filtruj_podle_dochuceni("", zdroje=kandidati)

    print("\nVýsledek pro 'kuřecí' + 'těstoviny' + prázdné dochucení:")
    lednice.vypis_seznam(kandidati)