"""
Laboratorio 2 - Teoria de la Computacion
Ejercicio 2: Balanceador de expresiones infix usando pila
"""

# Pares de simbolos que deben hacer match
PARES_CIERRE = {
    ')': '(',
    ']': '[',
    '}': '{'
}
ABREN = set(PARES_CIERRE.values())
CIERRAN = set(PARES_CIERRE.keys())


def balancear_linea(expresion):
    """
    Recorre la expresion caracter por caracter usando una pila.
    Regresa una tupla: (es_balanceada: bool, pasos: lista de strings)
    """
    pila = []
    pasos = []

    for i, char in enumerate(expresion):
        if char in ABREN:
            pila.append(char)
            pasos.append(f"Pos {i:>2} -> '{char}' (abre)  | PUSH  | Pila: {pila}")

        elif char in CIERRAN:
            if not pila:
                pasos.append(f"Pos {i:>2} -> '{char}' (cierra) | ERROR | Pila vacia, no hay que cerrar")
                return False, pasos

            tope = pila[-1]
            simbolo_esperado = PARES_CIERRE[char]

            if tope == simbolo_esperado:
                pila.pop()
                pasos.append(f"Pos {i:>2} -> '{char}' (cierra) | POP   | Hace match con '{tope}' | Pila: {pila}")
            else:
                pasos.append(f"Pos {i:>2} -> '{char}' (cierra) | ERROR | Se esperaba '{simbolo_esperado}' y estaba '{tope}'")
                return False, pasos
        # Cualquier otro caracter (letras, |, *, +, ?, etc.) se ignora para el balanceo

    if len(pila) == 0:
        return True, pasos
    else:
        pasos.append(f"Fin de linea -> Quedaron simbolos sin cerrar en la pila: {pila}")
        return False, pasos


def procesar_archivo(ruta_archivo):
    with open(ruta_archivo, "r", encoding="utf-8") as f:
        lineas = [linea.strip() for linea in f if linea.strip() != ""]

    for num_linea, expresion in enumerate(lineas, start=1):
        print("=" * 70)
        print(f"Linea {num_linea}: {expresion}")
        print("-" * 70)

        balanceada, pasos = balancear_linea(expresion)

        for paso in pasos:
            print(paso)

        print("-" * 70)
        if balanceada:
            print(f"Resultado: BALANCEADA")
        else:
            print(f"Resultado: NO BALANCEADA")
        print()


if __name__ == "__main__":
    procesar_archivo("expresiones.txt")