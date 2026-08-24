def rechner():
    operation = input("Wählen Sie die Operation (+, -, *, /): ")
    zahl1 = float(input("Geben Sie die erste Zahl ein: "))
    zahl2 = float(input("Geben Sie die zweite Zahl ein: "))

    if operation == '+':
        ergebnis = zahl1 + zahl2
    elif operation == '-':
        ergebnis = zahl1 - zahl2
    elif operation == '*':
        ergebnis = zahl1 * zahl2
    elif operation == '/':
        if zahl2 != 0:
            ergebnis = zahl1 / zahl2
        else:
            return "Fehler: Division durch Null!"
    else:
        return "Ungültige Operation!"

    return f"Das Ergebnis ist: {ergebnis}"

print(rechner())
