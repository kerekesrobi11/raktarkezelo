import csv
import os

FAJL = "raktar.csv"
MEZOK = ["nev", "mennyiseg", "egysegar", "minimum"]


class KRRaktar:
    def __init__(self, fajl=FAJL):
        self.fajl = fajl
        self.termekek = []
        self.betolt()

    def betolt(self):
        self.termekek = []
        if os.path.exists(self.fajl):
            with open(self.fajl, "r", newline="", encoding="utf-8") as f:
                for sor in csv.DictReader(f):
                    self.termekek.append({
                        "nev": sor["nev"],
                        "mennyiseg": int(sor["mennyiseg"]),
                        "egysegar": int(sor["egysegar"]),
                        "minimum": int(sor["minimum"]),
                    })

    def ment(self):
        with open(self.fajl, "w", newline="", encoding="utf-8") as f:
            iro = csv.DictWriter(f, fieldnames=MEZOK)
            iro.writeheader()
            iro.writerows(self.termekek)

    def hozzaad(self, nev, mennyiseg, egysegar, minimum):
        for t in self.termekek:
            if t["nev"].lower() == nev.lower():
                t.update(mennyiseg=mennyiseg, egysegar=egysegar, minimum=minimum)
                self.ment()
                return
        self.termekek.append({"nev": nev, "mennyiseg": mennyiseg,
                              "egysegar": egysegar, "minimum": minimum})
        self.ment()

    def mozgas(self, index, valtozas):
        uj = self.termekek[index]["mennyiseg"] + valtozas
        if uj < 0:
            return False
        self.termekek[index]["mennyiseg"] = uj
        self.ment()
        return True

    def torol(self, index):
        del self.termekek[index]
        self.ment()

    def alacsony_keszlet(self):
        return [t for t in self.termekek if t["mennyiseg"] < t["minimum"]]


def kr_osszertek(termekek):
    return sum(t["mennyiseg"] * t["egysegar"] for t in termekek)