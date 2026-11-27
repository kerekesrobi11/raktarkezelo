# Raktárkezelő

Kerekes Róbert (G8KGW1)


Egyszerű raktárkezelő program. A termékeket (név, mennyiség, egységár,
minimum készlet) táblázatban jeleníti meg, a beérkezést és kiadást lehet
rögzíteni. A minimum szint alatti termék piros színnel jelenik meg a
táblázatban és az oszlopdiagramon is. A program kiszámolja a raktár
összértékét, az adatokat CSV fájlba menti.

1. Töltsd le a repót (Download ZIP)
3. `python main.py`


- Indítás: `main.py`
- Alapablak: `root`
- Programnév: `app` (`KRRaktar`)

## Modulok és a bennük használt függvények
- **tkinter**: Tk, Frame, Label, Entry, Button, Canvas, bind, mainloop,
  create_rectangle, create_text; ttk.Treeview; messagebox.showwarning, askyesno
- **csv**: DictReader, DictWriter, writeheader, writerows
- **os**: path.exists
- **kr_modul**: KRRaktar osztály, kr_osszertek függvény

## Saját függvény
- `kr_osszertek()`: a raktár összértéke

## Osztály
- `KRRaktar`: betolt, ment, hozzaad, mozgas, torol, alacsony_keszlet

## Eseménykezelés
- gombkattintás (Mentés, Beérkezés, Kiadás, Törlés)
- dupla kattintás a táblázat során: adatok betöltése szerkesztésre
- `Delete` billentyű: kijelölt termék törlése