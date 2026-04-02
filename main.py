import os

def addieren(a, b):
    return a + b

def subtrahieren(a, b):
    return a - b

def multiplizieren(a, b):
    return a * b

def dividieren(a, b):
    if b == 0:
        return 'Fehler: Division durch 0!'
    return a / b

def potenz(a, b):
    return a ** b

def wurzel(a):
    if a < 0:
        return 'Fehler: Negative Zahl!'
    return a ** 0.5

def prozent(a, b):
    return (a * b) / 100

def menue():
    print('\033[96m--- Taschenrechner ---\033[0m')
    print('1. Addition')
    print('2. Subtraktion')
    print('3. Multiplikation')
    print('4. Division')
    print('5. Potenz')
    print('6. Wurzel')
    print('7. Prozent')
    print('8. Verlauf anzeigen')
    print('9. Verlauf löschen')
    print('0. Beenden')
    print('t. Letztes Ergebnis übernehmen')

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    verlauf = []
    letztes_ergebnis = None
    while True:
        clear_screen()
        menue()
        if letztes_ergebnis is not None:
            print(f'\033[92mLetztes Ergebnis: {letztes_ergebnis}\033[0m')
        wahl = input('\033[93mWähle eine Option (0-9/t): \033[0m')
        if wahl == '0':
            print('Beenden...')
            break
        elif wahl == '8':
            print('\033[95m--- Verlauf ---\033[0m')
            if not verlauf:
                print('Noch keine Berechnungen durchgeführt.')
            else:
                for eintrag in verlauf:
                    print(eintrag)
            input('Weiter mit Enter ...')
            continue
        elif wahl == '9':
            verlauf.clear()
            print('Verlauf gelöscht.')
            input('Weiter mit Enter ...')
            continue
        elif wahl == 't':
            if letztes_ergebnis is None:
                print('Kein Ergebnis vorhanden.')
                input('Weiter mit Enter ...')
                continue
            a = letztes_ergebnis
            try:
                b = float(input('Zweite Zahl: '))
            except ValueError:
                print('Bitte gültige Zahl eingeben!')
                input('Weiter mit Enter ...')
                continue
            op_map = {'1': addieren, '2': subtrahieren, '3': multiplizieren, '4': dividieren, '5': potenz, '7': prozent}
            op_name = {'1': '+', '2': '-', '3': '*', '4': '/', '5': '^', '7': '%'}
            print('Operationen: 1=+, 2=-, 3=*, 4=/, 5=^, 7=%')
            op = input('Wähle Operation: ')
            if op not in op_map:
                print('Ungültige Auswahl!')
                input('Weiter mit Enter ...')
                continue
            ergebnis = op_map[op](a, b)
            print('Ergebnis:', ergebnis)
            verlauf.append(f'{a} {op_name[op]} {b} = {ergebnis}')
            letztes_ergebnis = ergebnis
            input('Weiter mit Enter ...')
            continue
        elif wahl == '6':
            try:
                a = float(input('Zahl: '))
            except ValueError:
                print('Bitte gültige Zahl eingeben!')
                input('Weiter mit Enter ...')
                continue
            ergebnis = wurzel(a)
            print('Ergebnis:', ergebnis)
            verlauf.append(f'Wurzel({a}) = {ergebnis}')
            letztes_ergebnis = ergebnis
            input('Weiter mit Enter ...')
        elif wahl == '5':
            try:
                a = float(input('Basis: '))
                b = float(input('Exponent: '))
            except ValueError:
                print('Bitte gültige Zahlen eingeben!')
                input('Weiter mit Enter ...')
                continue
            ergebnis = potenz(a, b)
            print('Ergebnis:', ergebnis)
            verlauf.append(f'{a} ^ {b} = {ergebnis}')
            letztes_ergebnis = ergebnis
            input('Weiter mit Enter ...')
        elif wahl == '7':
            try:
                a = float(input('Wert: '))
                b = float(input('Prozent: '))
            except ValueError:
                print('Bitte gültige Zahlen eingeben!')
                input('Weiter mit Enter ...')
                continue
            ergebnis = prozent(a, b)
            print('Ergebnis:', ergebnis)
            verlauf.append(f'{b}% von {a} = {ergebnis}')
            letztes_ergebnis = ergebnis
            input('Weiter mit Enter ...')
        elif wahl in ['1', '2', '3', '4']:
            try:
                a = float(input('Erste Zahl: '))
                b = float(input('Zweite Zahl: '))
            except ValueError:
                print('Bitte gültige Zahlen eingeben!')
                input('Weiter mit Enter ...')
                continue
            if wahl == '1':
                ergebnis = addieren(a, b)
                op = '+'
            elif wahl == '2':
                ergebnis = subtrahieren(a, b)
                op = '-'
            elif wahl == '3':
                ergebnis = multiplizieren(a, b)
                op = '*'
            elif wahl == '4':
                ergebnis = dividieren(a, b)
                op = '/'
            print('Ergebnis:', ergebnis)
            verlauf.append(f'{a} {op} {b} = {ergebnis}')
            letztes_ergebnis = ergebnis
            input('Weiter mit Enter ...')
        else:
            print('Ungültige Auswahl!')
            input('Weiter mit Enter ...')

if __name__ == '__main__':
    main()
