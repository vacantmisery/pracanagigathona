# Symulator Wyprawy Łazika

## Co to w ogóle jest

To jest symulator misji badawczej na jakiejś pustynnej planecie. Sterujesz łazikiem (no, raczej wpisujesz parametry startowe i patrzysz co się stanie), zbiera próbki, omijasz kamienie, ładujesz się na stacjach słonecznych i próbujesz dotrzeć do celu zanim skończy Ci się energia albo kroki. Jest też wizualizacja w okienku turtle, więc widać gdzie ten twój pojazd się włóczył.

## Jak to odpalić

Potrzebujesz Pythona 3 (turtle jest wbudowane, więc nie musisz nic instalować). Po prostu:

```bash
python lazik_symulator.py
```

I tyle. Program zapyta Cię o parę rzeczy na starcie, potem leci symulacja i rysuje trasę.

## Co wpisujesz na początku

- **Nazwa wyprawy** — cokolwiek, domyślnie "Aurora" (tak jak postać z leauge of legends)
- **Rozmiar świata** — od `-N` do `N`, domyślnie 100
- **Pozycja startowa (X, Y)** — gdzie łazik startuje
- **Kąt startowy** — w stopniach, 0 to w prawo
- **Energia** — ile ma baterii na start, domyślnie 100
- **Cel (X, Y)** — gdzie ma dojechać
- **Poziom trudności** — łatwy / normalny / trudny (zmienia liczbę przeszkód i szansę na randomowe zdarzenia)
- **Strategia jazdy** — ostrożna / zrównoważona / szybka (inny krok, skręt i koszt energii)

Wszędzie możesz wcisnąć Enter żeby przyjąć wartość domyślną, więc nie musisz się bawić w wypisywanie wszystkiego ręcznie.

## Co się dzieje w trakcie

Łazik idzie krok po kroku w stronę celu, ale:
- Losowo go znosi (symulacja terenu/wiatru/whatever)
- Może wpaść na **stację solarną** (+energia), **rumowisko** (cofka i -energia), **ruchome piaski** (wolniej i -energia) albo **punkt badawczy** (+punkty)
- Co jakiś czas triggeruje się **random event** — burza pyłowa, znalezisko starej baterii albo drobna awaria
- Jeśli wyjedzie za granicę świata, dostaje kopa w postaci -12 energii i zatrzymanie
- W okienku turtle widać całą trasę, kropki elementów, start i cel

## Jak się kończy

Wyprawa kończy się gdy:
- dotrzesz do celu (sukces, +100 pkt)
- energia spadnie do zera (porażka)
- skończą się kroki (częściowy sukces jeśli jesteś blisko celu, porażka jeśli daleko)
- walniesz w granicę świata i nie masz już energii

Na koniec dostajesz raport z punktacją. Punkty dostajesz za dotarcie do celu, zebrane próbki, pozostałą energię i bliskość celu (nawet jak nie dotarłeś idealnie).

## Uwagi techniczne

- Jak nie masz GUI albo turtle się wywali, symulacja dalej leci w trybie tekstowym — nie zawiesza się.
- Po zakończeniu pyta czy chcesz jeszcze raz (`t` = tak, `n` = nie i kończymy).

**Autor:** Nie lubię turtla :(, jestem bardziej c++ type of guy. Jestem prawie przekonany że odpadam w tym etapie, bo konkuruję z naprawdę genialnymi zawodnikami, ale to była naprawde spoko przygoda :D
