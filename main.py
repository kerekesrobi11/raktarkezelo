import tkinter as tk
from tkinter import ttk, messagebox
from kr_modul import KRRaktar, kr_osszertek

root = tk.Tk()
root.title("Raktárkezelő")
root.resizable(False, False)

app = KRRaktar()

def frissit():
    for sor in tabla.get_children():
        tabla.delete(sor)
    for i, t in enumerate(app.termekek):
        cimke = ("alacsony",) if t["mennyiseg"] < t["minimum"] else ()
        tabla.insert("", "end", iid=str(i), tags=cimke,
                     values=(t["nev"], t["mennyiseg"], t["egysegar"], t["minimum"]))
    rajzol()
    ertek = f"{kr_osszertek(app.termekek):,}".replace(",", " ")
    osszeg.config(text=f"Összérték: {ertek} Ft")
    db = len(app.alacsony_keszlet())
    figyelmeztetes.config(text=f"Minimum alatt: {db} termék" if db else "")


def rajzol():
    canvas.delete("all")
    lista = app.termekek[:10]
    if not lista:
        return
    maximum = max(t["mennyiseg"] for t in lista) or 1
    for i, t in enumerate(lista):
        x0 = 20 + i * 47
        magassag = t["mennyiseg"] / maximum * 130
        szin = "#e74c3c" if t["mennyiseg"] < t["minimum"] else "#27ae60"
        canvas.create_rectangle(x0, 160 - magassag, x0 + 35, 160, fill=szin)
        canvas.create_text(x0 + 17, 150 - magassag, text=str(t["mennyiseg"]))
        canvas.create_text(x0 + 17, 172, text=t["nev"][:7], font=("Arial", 7))


def kijelolt():
    sel = tabla.selection()
    return int(sel[0]) if sel else None


def szam(mezo, nev):
    try:
        ertek = int(mezo.get())
        if ertek < 0:
            raise ValueError
        return ertek
    except ValueError:
        messagebox.showwarning("Hiba", f"A(z) {nev} legyen nemnegatív egész szám!")
        return None


def hozzaad():
    nev = nev_mezo.get().strip()
    if not nev:
        messagebox.showwarning("Hiba", "Add meg a termék nevét!")
        return
    mennyiseg = szam(menny_mezo, "mennyiség")
    ar = szam(ar_mezo, "egységár")
    minimum = szam(min_mezo, "minimum")
    if None in (mennyiseg, ar, minimum):
        return
    app.hozzaad(nev, mennyiseg, ar, minimum)
    for mezo in (nev_mezo, menny_mezo, ar_mezo, min_mezo):
        mezo.delete(0, "end")
    frissit()


def mozgas(irany):
    index = kijelolt()
    if index is None:
        messagebox.showinfo("Info", "Előbb jelölj ki egy terméket!")
        return
    db = szam(mozgas_mezo, "mozgás mennyisége")
    if db is None:
        return
    if not app.mozgas(index, irany * db):
        messagebox.showwarning("Hiba", "Nincs elég készlet a kiadáshoz!")
        return
    frissit()
    tabla.selection_set(str(index))


def torles(event=None):
    index = kijelolt()
    if index is None:
        return
    if messagebox.askyesno("Törlés", f"Törlöd: {app.termekek[index]['nev']}?"):
        app.torol(index)
        frissit()


def dupla_kattintas(event):
    index = kijelolt()
    if index is None:
        return
    t = app.termekek[index]
    for mezo, ertek in ((nev_mezo, t["nev"]), (menny_mezo, t["mennyiseg"]),
                        (ar_mezo, t["egysegar"]), (min_mezo, t["minimum"])):
        mezo.delete(0, "end")
        mezo.insert(0, ertek)


tabla = ttk.Treeview(root, columns=("nev", "menny", "ar", "min"),
                     show="headings", height=8)
for oszlop, fejlec, szelesseg in (("nev", "Név", 180), ("menny", "Mennyiség", 90),
                                  ("ar", "Egységár (Ft)", 110), ("min", "Minimum", 90)):
    tabla.heading(oszlop, text=fejlec)
    tabla.column(oszlop, width=szelesseg)
tabla.tag_configure("alacsony", background="#f5b7b1")
tabla.pack(padx=10, pady=10)

urlap = tk.Frame(root)
urlap.pack()
nev_mezo, menny_mezo, ar_mezo, min_mezo = (tk.Entry(urlap, width=w) for w in (18, 8, 10, 8))
for oszlop, (felirat, mezo) in enumerate((("Név", nev_mezo), ("Mennyiség", menny_mezo),
                                          ("Egységár", ar_mezo), ("Minimum", min_mezo))):
    tk.Label(urlap, text=felirat).grid(row=0, column=oszlop)
    mezo.grid(row=1, column=oszlop, padx=3)
tk.Button(urlap, text="Mentés", command=hozzaad).grid(row=1, column=4, padx=6)

mozgas_keret = tk.Frame(root)
mozgas_keret.pack(pady=8)
tk.Label(mozgas_keret, text="Mozgás mennyisége:").pack(side="left")
mozgas_mezo = tk.Entry(mozgas_keret, width=6)
mozgas_mezo.insert(0, "1")
mozgas_mezo.pack(side="left", padx=4)
tk.Button(mozgas_keret, text="Beérkezés (+)", command=lambda: mozgas(1)).pack(side="left", padx=3)
tk.Button(mozgas_keret, text="Kiadás (-)", command=lambda: mozgas(-1)).pack(side="left", padx=3)
tk.Button(mozgas_keret, text="Törlés", command=torles).pack(side="left", padx=3)

canvas = tk.Canvas(root, width=500, height=185, bg="white")
canvas.pack(padx=10)

osszeg = tk.Label(root, font=("Arial", 11, "bold"))
osszeg.pack(pady=(6, 0))
figyelmeztetes = tk.Label(root, fg="red")
figyelmeztetes.pack(pady=(0, 8))

root.bind("<Delete>", torles)
tabla.bind("<Double-1>", dupla_kattintas)

frissit()
root.mainloop()