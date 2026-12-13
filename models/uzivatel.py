"""
Modul uzivatel.py definuje třídu Uzivatel pro sledování postupu kuchaře:
získaných XP, aktuální úrovně, titulu a historie uvařených receptů.
"""
# : Herní profil kuchaře - zapouzdřuje výpočet XP, úrovní, titulů a historii vaření.

from models import recept


class Uzivatel:
    """Reprezentuje profil uživatele / kuchaře v aplikaci."""

    XP_NA_LEVEL = 100

    def __init__(self, jmeno="Kuchař", xp=0, historie=None):
        ciste_jmeno = jmeno.strip()
        self.jmeno = ciste_jmeno if ciste_jmeno else "Kuchař"
        self.xp = max(0, int(xp))
        self.historie = [] if historie is None else list(historie)

    @property
    def uroven(self):
        """Vypočítá aktuální úroveň (level) na základě nasbíraných XP."""
        return (self.xp // self.XP_NA_LEVEL) + 1

    def titul(self):
        """Vrátí kuchařský titul podle aktuální úrovně."""
        lvl = self.uroven
        if lvl == 1:
            return "Začátečník u plotny"
        if lvl == 2:
            return "Pomocník šéfkuchaře"
        if lvl <= 4:
            return "Zkušený kuchař"
        return "Mistr lednice"

    def pridej_xp(self, body):
        """Přičte XP (pokud jsou kladné) a vrátí True, pokud došlo k postupu na vyšší level."""
        if body <= 0:
            return False

        stary_level = self.uroven
        self.xp += int(body)
        return self.uroven > stary_level

    def uvar_recept(self, recept):
        """Zaznamená uvaření receptu, přičte jeho XP odměnu a vrátí True při level-upu."""
        self.historie.append(recept.nazev)
        return self.pridej_xp(recept.xp_odmena)

    def vypis_profil(self):
        """Přehledně vypíše stav profilu, XP, úroveň a historii vaření."""
        xp_do_dalsiho = self.XP_NA_LEVEL - (self.xp % self.XP_NA_LEVEL)
        print(f"\n=== PROFIL KUCHAŘE: {self.jmeno} ===")
        print(f"Úroveň: {self.uroven} ({self.titul()})")
        print(f"Celkem XP: {self.xp} (do další úrovně zbývá {xp_do_dalsiho} XP)")
        print(f"Uvařených jídel: {len(self.historie)}")
        
def vypis_profil(self):
        """Přehledně vypíše stav profilu, XP, úroveň a historii vaření."""
        xp_do_dalsiho = self.XP_NA_LEVEL - (self.xp % self.XP_NA_LEVEL)
        print(f"\n=== PROFIL KUCHAŘE: {self.jmeno} ===")
        print(f"Úroveň: {self.uroven} ({self.titul()})")
        print(f"Celkem XP: {self.xp} (do další úrovně zbývá {xp_do_dalsiho} XP)")
        print(f"Uvařených jídel: {len(self.historie)}")

        if self.historie:
            print("Poslední uvařené recepty:")
            for poradi, nazev in enumerate(self.historie, start=1):
                print(f"  {poradi}. {nazev}")

def __str__(self):
        return f"{self.jmeno} – lvl {self.uroven} ({self.xp} XP)"   


# --- RYCHLÁ ZKOUŠKA TOHOTO SOUBORU ---
if __name__ == "__main__":
    from models.recept import Recept
    from models.suroviny import Maso, Priloha, Koreni, Omacka

    hrac = Uzivatel("Matěj")
    hrac.vypis_profil()

    ukazkovy_recept = Recept(
        nazev="Kuřecí na kari s rýží",
        maso=Maso("kuřecí", 20),
        priloha=Priloha("rýže", True),
        koreni=Koreni("kari", 2),
        omacka=Omacka("smetanová", "smetanový"),
        postup=["Nakrájej maso.", "Uvař rýži.", "Orestuj a zalij omáčkou."],
        xp_odmena=60,
    )

    level_up_1 = hrac.uvar_recept(ukazkovy_recept)
    print("\nPo 1. receptu (60 XP), level up:", level_up_1)

    level_up_2 = hrac.uvar_recept(ukazkovy_recept)
    print("Po 2. receptu (dalších 60 XP = 120 XP), level up:", level_up_2)

    hrac.vypis_profil()