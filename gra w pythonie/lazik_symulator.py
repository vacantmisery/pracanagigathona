import math
import random
import turtle


# slownik co trzyma typy rzeczy na mapce
RZECZY_TYPY = {
    "stac": {
        "sym": "S",
        "naz": "stacja solarna",
        "opis": "lazik doladowuje energie",
    },
    "kam": {
        "sym": "X",
        "naz": "rumowisko skalne",
        "opis": "lazik traci energie i odbija sie od przeszkody",
    },
    "syp": {
        "sym": "~",
        "naz": "ruchome piaski",
        "opis": "teren spowalnia wyprawe i zabiera energie",
    },
    "bad": {
        "sym": "C",
        "naz": "punkt badawczy",
        "opis": "lazik zbiera probki i zwieksza wynik",
    },
}


def czytaj_txt(pytanie, domysl):
    wpis = input(f"{pytanie} [{domysl}]: ").strip()
    return wpis if wpis else domysl


def czytaj_int(pytanie, domysl, min_v=None, max_v=None):
    while True:
        raw = input(f"{pytanie} [{domysl}]: ").strip()
        if raw == "":
            return domysl
        try:
            val = int(raw)
        except ValueError:
            print("To nie jest liczba calkowita. Sprobuj ponownie.")
            continue
        if min_v is not None and val < min_v:
            print(f"Wartosc musi byc co najmniej {min_v}.")
            continue
        if max_v is not None and val > max_v:
            print(f"Wartosc moze wynosic najwyzej {max_v}.")
            continue
        return val


def czytaj_float(pytanie, domysl, min_v=None, max_v=None):
    while True:
        raw = input(f"{pytanie} [{domysl}]: ").strip().replace(",", ".")
        if raw == "":
            return float(domysl)
        try:
            val = float(raw)
        except ValueError:
            print("To nie jest poprawna liczba. Sprobuj ponownie.")
            continue
        if min_v is not None and val < min_v:
            print(f"Wartosc musi byc co najmniej {min_v}.")
            continue
        if max_v is not None and val > max_v:
            print(f"Wartosc moze wynosic najwyzej {max_v}.")
            continue
        return val


def czytaj_wyb(pytanie, opcje, domysl):
    tekst = "/".join(opcje)
    while True:
        wpis = input(f"{pytanie} ({tekst}) [{domysl}]: ").strip().lower()
        if wpis == "":
            return domysl
        if wpis in opcje:
            return wpis
        print("Nie znam takiej opcji. Wybierz jedna z podanych.")


def przycnij(val, mini, maxi):
    return max(mini, min(val, maxi))


def odl(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def kat_do(pos, cel):
    dx = cel[0] - pos[0]
    dy = cel[1] - pos[1]
    return math.degrees(math.atan2(dy, dx)) % 360


def delta_kat(aktualny, chciany):
    return (chciany - aktualny + 180) % 360 - 180


def idz_kat(pos, kat, krok):
    rad = math.radians(kat)
    nx = pos[0] + math.cos(rad) * krok
    ny = pos[1] + math.sin(rad) * krok
    return nx, ny


def gen_rzeczy(granica, trud):
    bonus = {"latwy": 0, "normalny": 2, "trudny": 4}[trud]
    ile = 8 + bonus
    typy = ["stac", "kam", "syp", "bad"]
    rzeczy = []
    for i in range(ile):
        t = typy[i % len(typy)]
        rzeczy.append({
            "typ": t,
            "x": random.randint(-granica + 15, granica - 15),
            "y": random.randint(-granica + 15, granica - 15),
            "odw": False,
        })
    return rzeczy


def pokaz_rzeczy(rzeczy):
    print("\nElementy swiata:")
    for el in rzeczy:
        info = RZECZY_TYPY[el["typ"]]
        print(f"  {info['sym']} {info['naz']}: ({el['x']}, {el['y']}) - {info['opis']}")


def turtle_init(granica, start_pos, cel, rzeczy):
    ekran = turtle.Screen()
    ekran.title("Trasa wyprawy lazika")
    ekran.setup(width=900, height=900)
    ekran.tracer(0)

    skala = 360 / granica
    rys = turtle.Turtle(visible=False)
    rys.speed(0)
    rys.penup()

    def skaluj(pkt):
        return pkt[0] * skala, pkt[1] * skala

    # ramka swiata
    rys.color("black")
    rys.pensize(2)
    mx, my = skaluj((-granica, -granica))
    Mx, My = skaluj((granica, granica))
    rys.goto(mx, my); rys.pendown()
    rys.goto(Mx, my)
    rys.goto(Mx, My)
    rys.goto(mx, My)
    rys.goto(mx, my)
    rys.penup()

    # osie x i y
    rys.color("gray"); rys.pensize(1)
    rys.goto(mx, 0); rys.pendown(); rys.goto(Mx, 0); rys.penup()
    rys.goto(0, my); rys.pendown(); rys.goto(0, My); rys.penup()

    # kropki rzeczy na mapie
    kolory = {"stac": "green", "kam": "brown", "syp": "orange", "bad": "blue"}
    for el in rzeczy:
        info = RZECZY_TYPY[el["typ"]]
        rys.goto(skaluj((el["x"], el["y"])))
        rys.color(kolory[el["typ"]])
        rys.dot(11)
        rys.write(info["sym"], align="center", font=("Arial", 9, "bold"))

    # start i cel
    rys.goto(skaluj(start_pos))
    rys.color("darkgreen")
    rys.dot(14)
    rys.write(" START", align="left", font=("Arial", 10, "bold"))

    rys.goto(skaluj(cel))
    rys.color("red")
    rys.dot(14)
    rys.write(" CEL", align="left", font=("Arial", 10, "bold"))

    # lazik
    lazik = turtle.Turtle()
    lazik.shape("turtle")
    lazik.color("purple")
    lazik.pensize(3)
    lazik.penup()
    lazik.goto(skaluj(start_pos))
    lazik.pendown()

    ekran.update()
    return ekran, lazik, skaluj


def zaznacz_koniec(lazik, skaluj, pos):
    lazik.penup()
    lazik.goto(skaluj(pos))
    lazik.color("red")
    lazik.dot(16)
    lazik.write(" KONIEC", align="left", font=("Arial", 10, "bold"))
    lazik.getscreen().update()


def zbierz_cfg():
    print("\n=== Symulator wyprawy po dwuwymiarowym swiecie ===")
    print("Motyw: misja lazika badawczego na nieznanej pustynnej planecie.")
    print("Podaj parametry startowe. Enter przyjmuje wartosc domyslna.")

    nazwa = czytaj_txt("Nazwa lazika lub wyprawy", "Aurora")
    granica = czytaj_int("Rozmiar swiata od -N do N na osiach x i y", 100, 50, 250)
    sx = czytaj_float("Pozycja startowa X", -70, -granica, granica)
    sy = czytaj_float("Pozycja startowa Y", -70, -granica, granica)
    kat = czytaj_float("Kat startowy w stopniach, 0 oznacza w prawo", 35, 0, 359)
    energia = czytaj_int("Poczatkowa energia lazika", 100, 20, 300)
    cx = czytaj_float("Cel wyprawy X", 70, -granica, granica)
    cy = czytaj_float("Cel wyprawy Y", 70, -granica, granica)
    trud = czytaj_wyb("Poziom trudnosci", ["latwy", "normalny", "trudny"], "normalny")
    styl = czytaj_wyb("Strategia jazdy", ["ostrozna", "zrownowazona", "szybka"], "zrownowazona")

    return {
        "nazwa": nazwa,
        "granica": granica,
        "start_pos": (sx, sy),
        "kat": kat,
        "energia": energia,
        "cel": (cx, cy),
        "trud": trud,
        "styl": styl,
    }


def ustaw_styl(styl):
    return {
        "ostrozna": {"krok_dl": 10, "skret": 25, "koszt_en": 5},
        "zrownowazona": {"krok_dl": 14, "skret": 35, "koszt_en": 7},
        "szybka": {"krok_dl": 19, "skret": 50, "koszt_en": 10},
    }[styl]


def ustaw_trud(trud):
    return {
        "latwy": {"max_krok": 28, "szansa_los": 0.18, "zasieg": 12},
        "normalny": {"max_krok": 24, "szansa_los": 0.28, "zasieg": 14},
        "trudny": {"max_krok": 20, "szansa_los": 0.38, "zasieg": 16},
    }[trud]


def efekt_rzeczy(el, pos, pos_stara, energia, pkt, logi):
    info = RZECZY_TYPY[el["typ"]]
    msg = f"Element swiata: {info['naz']} ({info['sym']}). "

    if el["typ"] == "stac":
        energia += 22
        msg += "Panele sloneczne doladowaly akumulatory: +22 energii."
    elif el["typ"] == "kam":
        energia -= 14
        pos = pos_stara
        msg += "Rumowisko blokuje droge: -14 energii i powrot na poprzednia pozycje."
    elif el["typ"] == "syp":
        energia -= 11
        pos = ((pos[0] + pos_stara[0]) / 2.0, (pos[1] + pos_stara[1]) / 2.0)
        msg += "Ruchome piaski skracaja ruch o polowe: -11 energii."
    elif el["typ"] == "bad":
        pkt += 30
        msg += "Zebrano probki badawcze: +30 punktow."

    el["odw"] = True
    logi.append(msg)
    return pos, energia, pkt, msg


def efekt_los(pos, kat, energia, pkt, trud, logi):
    roll = random.choice(["burza", "znalezisko", "awaria", "cisza"])
    msg = None

    if roll == "burza":
        obrot = random.randint(-45, 45)
        kat = (kat + obrot) % 360
        energia -= 8
        msg = f"Zdarzenie losowe: burza pylowa zmienila kat o {obrot} stopni i zabrala 8 energii."
    elif roll == "znalezisko":
        bonus = random.randint(10, 20)
        energia += bonus
        pkt += 10
        msg = f"Zdarzenie losowe: znaleziono stara baterie. +{bonus} energii i +10 punktow."
    elif roll == "awaria":
        loss = 8 if trud == "latwy" else 13
        energia -= loss
        pos = (pos[0] - 4, pos[1] - 4)
        msg = f"Zdarzenie losowe: drobna awaria kola. -{loss} energii i cofniecie pozycji o 4 pola na obu osiach."

    if msg:
        logi.append(msg)
    return pos, kat, energia, pkt, msg


def start_info(cfg, max_krok):
    print("\n=== Start wyprawy ===")
    print(f"Nazwa wyprawy/lazika: {cfg['nazwa']}")
    print(f"Pozycja startowa: ({cfg['start_pos'][0]:.1f}, {cfg['start_pos'][1]:.1f})")
    print(f"Kat startowy: {cfg['kat']:.1f} stopni")
    print(f"Poczatkowa energia: {cfg['energia']}")
    print(f"Granice swiata: od -{cfg['granica']} do {cfg['granica']} na X i Y")
    print(f"Cel wyprawy: ({cfg['cel'][0]:.1f}, {cfg['cel'][1]:.1f})")
    print(f"Poziom trudnosci: {cfg['trud']}")
    print(f"Strategia jazdy: {cfg['styl']}")
    print(f"Warunki konca: dotarcie do celu, brak energii, limit {max_krok} krokow albo wyjazd poza swiat.")


def symuluj(cfg):
    random.seed()
    trud = ustaw_trud(cfg["trud"])
    styl = ustaw_styl(cfg["styl"])
    rzeczy = gen_rzeczy(cfg["granica"], cfg["trud"])
    pos = cfg["start_pos"]
    start_pos = cfg["start_pos"]
    cel = cfg["cel"]
    kat = cfg["kat"]
    energia = cfg["energia"]
    max_krok = trud["max_krok"]
    granica = cfg["granica"]
    pkt = 0
    kroki = 0
    czemu = ""
    wynik = "porazka"
    logi = []
    trasa = [pos]

    start_info(cfg, max_krok)
    pokaz_rzeczy(rzeczy)

    ekran = None
    lazik = None
    skaluj = None
    try:
        ekran, lazik, skaluj = turtle_init(granica, start_pos, cel, rzeczy)
    except turtle.Terminator:
        print("\nNie udalo sie uruchomic okna turtle, ale symulacja tekstowa trwa dalej.")
    except Exception as blad:
        print(f"\nTurtle nie jest dostepne ({blad}). Symulacja tekstowa trwa dalej.")

    while True:
        # warunki stopu
        if odl(pos, cel) <= 10:
            czemu = "lazik dotarl do celu"
            wynik = "sukces"
            pkt += 100
            break
        if energia <= 0:
            czemu = "energia spadla do zera"
            wynik = "porazka"
            break
        if kroki >= max_krok:
            czemu = "osiagnieto limit krokow"
            wynik = "czesciowy sukces" if odl(pos, cel) <= 35 else "porazka"
            break

        kroki += 1
        en_przed = energia
        pos_stara = pos

        # ruch w strone celu z driftem
        chciany = kat_do(pos, cel)
        skret = przycnij(delta_kat(kat, chciany), -styl["skret"], styl["skret"])
        drift = random.randint(-9, 9)
        kat = (kat + skret + drift) % 360
        krok_dl = styl["krok_dl"]
        energia -= styl["koszt_en"]

        pos = idz_kat(pos, kat, krok_dl)
        akcja = f"skret o {skret:.1f} stopni w strone celu, losowe znoszenie {drift:+d} stopni, ruch {krok_dl} jednostek"

        # czy wyszedl za swiat
        poza = (
            pos[0] < -granica or pos[0] > granica or
            pos[1] < -granica or pos[1] > granica
        )

        print(f"\n--- Krok {kroki} ---")
        print(f"Decyzja/ruch: {akcja}")
        print(f"Pozycja przed ruchem: ({pos_stara[0]:.1f}, {pos_stara[1]:.1f})")
        print(f"Energia przed krokiem: {en_przed}")

        if poza:
            pos = (
                przycnij(pos[0], -granica, granica),
                przycnij(pos[1], -granica, granica),
            )
            energia -= 12
            czemu = "lazik uderzyl w granice swiata"
            logi.append("Granica swiata: pozycja zostala ograniczona, -12 energii.")
            print("Granica swiata: lazik probowal wyjechac poza obszar, wiec zostal zatrzymany.")
            print("Skutek: -12 energii za awaryjne hamowanie przy krawedzi mapy.")

        # sprawdz czy trafil na cos z rzeczy
        msg_rzecz = None
        for el in rzeczy:
            if not el["odw"] and odl(pos, (el["x"], el["y"])) <= trud["zasieg"]:
                pos, energia, pkt, msg_rzecz = efekt_rzeczy(el, pos, pos_stara, energia, pkt, logi)
                break

        # random szansa event
        msg_los = None
        if random.random() < trud["szansa_los"]:
            pos, kat, energia, pkt, msg_los = efekt_los(pos, kat, energia, pkt, cfg["trud"], logi)
            pos = (
                przycnij(pos[0], -granica, granica),
                przycnij(pos[1], -granica, granica),
            )

        trasa.append(pos)
        # update grafiki
        if lazik is not None and skaluj is not None:
            lazik.goto(skaluj(pos))
            lazik.setheading(kat)
            ekran.update()

        print(f"Pozycja po kroku: ({pos[0]:.1f}, {pos[1]:.1f})")
        print(f"Energia po kroku: {energia}")
        print(f"Kat po kroku: {kat:.1f} stopni")
        print(f"Odleglosc od celu: {odl(pos, cel):.1f}")
        if msg_rzecz:
            print(msg_rzecz)
        else:
            print("Element swiata: brak kontaktu w tym kroku.")
        if msg_los:
            print(msg_los)
        else:
            print("Zdarzenie losowe: nic szczegolnego sie nie wydarzylo.")
        print("Wyjasnienie: energia zmienila sie przez koszt ruchu, a dodatkowo przez elementy mapy lub zdarzenia, jesli wystapily.")

        if poza:
            wynik = "porazka" if energia <= 0 else "czesciowy sukces"
            break

    if lazik is not None and skaluj is not None:
        zaznacz_koniec(lazik, skaluj, pos)

    # pkt koncowe, troche magii
    odl_koniec = odl(pos, cel)
    if wynik == "czesciowy sukces":
        pkt += max(0, int(60 - odl_koniec))
    pkt += max(0, int(energia / 2))
    pkt += max(0, int(100 - odl_koniec))

    raport_koniec(cfg, pos, kroki, energia, logi, czemu, wynik, pkt, trasa)
    return ekran


def raport_koniec(cfg, koniec_pos, kroki, energia, logi, czemu, wynik, pkt, trasa):
    print("\n=== Raport koncowy wyprawy ===")
    print(f"Nazwa wyprawy/lazika: {cfg['nazwa']}")
    print("Parametry poczatkowe:")
    print(f"  start: ({cfg['start_pos'][0]:.1f}, {cfg['start_pos'][1]:.1f}), kat: {cfg['kat']:.1f} stopni, energia: {cfg['energia']}")
    print(f"  cel: ({cfg['cel'][0]:.1f}, {cfg['cel'][1]:.1f}), swiat: -{cfg['granica']}..{cfg['granica']}, trudnosc: {cfg['trud']}, strategia: {cfg['styl']}")
    print(f"Koncowa pozycja: ({koniec_pos[0]:.1f}, {koniec_pos[1]:.1f})")
    print(f"Liczba wykonanych krokow: {kroki}")
    print(f"Pozostala energia: {energia}")
    print(f"Przyczyna zakonczenia: {czemu}")
    print(f"Wynik wyprawy: {wynik.upper()}")
    print(f"Punkty koncowe: {pkt}")
    print(f"Dlugosc zapisanej trasy: {len(trasa)} punktow")
    print("Najwazniejsze zdarzenia i odwiedzone elementy:")
    if logi:
        for item in logi:
            print(f"  - {item}")
    else:
        print("  - Brak specjalnych zdarzen; wyprawa przebiegla spokojnie.")


def main():
    while True:
        cfg = zbierz_cfg()
        symuluj(cfg)
        print("\nTrasa zostala narysowana w oknie turtle.")
        jeszcze = czytaj_wyb("Czy uruchomic kolejna symulacje", ["t", "n"], "n")
        if jeszcze != "t":
            print("Koniec programu. Dziekuje za uruchomienie symulatora.")
            try:
                input("Nacisnij Enter, aby zamknac okno turtle i program...")
                turtle.bye()
            except turtle.Terminator:
                pass
            break
        try:
            turtle.clearscreen()
        except turtle.Terminator:
            pass


if __name__ == "__main__":
    main()
