"""
Modul storage.py zajišťuje ukládání a načítání profilu uživatele
a receptů do souborů JSON ve složce data/.
"""
# Vrstva pro ukládání (serializaci) objektů do JSON a jejich zpětné načítání.
import json
from pathlib import Path

from models.recept import Recept
from models.suroviny import Koreni, Maso, Omacka, Priloha
from models.uzivatel import Uzivatel

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
PROFIL_SOUBOR = DATA_DIR / "profil.json"
RECEPTY_SOUBOR = DATA_DIR / "recepty.json"


def _zajisti_slozku_data():
    """Zajistí, aby existovala složka data/."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def _druhy_atribut(surovina, vychozi):
    """Bezpečně přečte druhý atribut suroviny (např. doba_pripravy, je_varena, mnozstvi, druh)."""
    for klic, hodnota in vars(surovina).items():
        if klic != "nazev":
            return hodnota
    return vychozi


def uloz_profil(uzivatel, cesta=PROFIL_SOUBOR):
    """Uloží profil uživatele do JSON souboru."""
    _zajisti_slozku_data()
    data = {
        "jmeno": uzivatel.jmeno,
        "xp": uzivatel.xp,
        "historie": list(uzivatel.historie),
    }
    with open(cesta, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def nacti_profil(cesta=PROFIL_SOUBOR):
    """Načte profil uživatele z JSON souboru, nebo vrátí nový výchozí profil."""
    soubor = Path(cesta)
    if not soubor.exists():
        return Uzivatel()

    try:
        with open(soubor, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, OSError):
        return Uzivatel()

    return Uzivatel(
        jmeno=data.get("jmeno", "Kuchař"),
        xp=data.get("xp", 0),
        historie=data.get("historie", []),
    )


def _recept_na_slovnik(recept):
    """Převede objekt Recept na slovník vhodný pro JSON."""
    return {
        "nazev": recept.nazev,
        "maso": {
            "nazev": recept.maso.nazev,
            "doba_pripravy": _druhy_atribut(recept.maso, 15),
        },
        "priloha": {
            "nazev": recept.priloha.nazev,
            "parametr": _druhy_atribut(recept.priloha, True),
        },
        "koreni": {
            "nazev": recept.koreni.nazev,
            "parametr": _druhy_atribut(recept.koreni, 1),
        },
        "omacka": {
            "nazev": recept.omacka.nazev,
            "parametr": _druhy_atribut(recept.omacka, "základní"),
        },
        "postup": list(getattr(recept, "postup", [])),
        "xp_odmena": getattr(recept, "xp_odmena", 20),
    }


def _slovnik_na_recept(polozka):
    """Složí objekt Recept ze slovníku načteného z JSON."""
    maso_data = polozka["maso"]
    priloha_data = polozka["priloha"]
    koreni_data = polozka["koreni"]
    omacka_data = polozka["omacka"]

    return Recept(
        nazev=polozka["nazev"],
        maso=Maso(maso_data["nazev"], maso_data.get("doba_pripravy", 15)),
        priloha=Priloha(priloha_data["nazev"], priloha_data.get("parametr", True)),
        koreni=Koreni(koreni_data["nazev"], koreni_data.get("parametr", 1)),
        omacka=Omacka(omacka_data["nazev"], omacka_data.get("parametr", "základní")),
        postup=polozka.get("postup", []),
        xp_odmena=polozka.get("xp_odmena", 20),
    )


def uloz_recepty(recepty, cesta=RECEPTY_SOUBOR):
    """Uloží seznam objektů Recept do JSON souboru."""
    _zajisti_slozku_data()
    data = [_recept_na_slovnik(r) for r in recepty]
    with open(cesta, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def nacti_recepty(cesta=RECEPTY_SOUBOR):
    """Načte seznam objektů Recept z JSON souboru."""
    soubor = Path(cesta)
    if not soubor.exists():
        return []

    try:
        with open(soubor, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, OSError):
        return []

    return [_slovnik_na_recept(polozka) for polozka in data]



if __name__ == "__main__":
    hrac = Uzivatel("Matěj", xp=120, historie=["Kuřecí na kari s rýží"])
    uloz_profil(hrac)
    nacteny_hrac = nacti_profil()
    nacteny_hrac.vypis_profil()

    ukazkovy_recept = Recept(
        nazev="Kuřecí na kari s rýží",
        maso=Maso("kuřecí", 20),
        priloha=Priloha("rýže", True),
        koreni=Koreni("kari", 2),
        omacka=Omacka("smetanová", "smetanový"),
        postup=["Nakrájej maso.", "Uvař rýži.", "Orestuj a zalij omáčkou."],
        xp_odmena=60,
    )
    uloz_recepty([ukazkovy_recept])
    nactene_recepty = nacti_recepty()
    print("\nNačteno receptů:", len(nactene_recepty))
    for r in nactene_recepty:
        print(" -", r.nazev, f"({r.xp_odmena} XP)")