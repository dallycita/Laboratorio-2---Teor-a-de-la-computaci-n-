"""
Laboratorio 2 - Teoria de la Computacion
Ejercicio 3: Algoritmo Shunting Yard para convertir regex infix a postfix
"""

OPERADORES_BINARIOS = {'|': 1, '·': 2}
OPERADORES_UNARIOS = {'*': 3, '+': 3, '?': 3}
PRECEDENCIA = {**OPERADORES_BINARIOS, **OPERADORES_UNARIOS}


def tokenizar(expr):
    """Convierte el string en una lista de tokens, verificando caracteres escapados con \\ """
    tokens = []
    i = 0
    while i < len(expr):
        c = expr[i]
        if c == '\\' and i + 1 < len(expr):
            tokens.append(expr[i:i + 2])  # ej. '\(' se guarda como UN solo token literal
            i += 2
        else:
            tokens.append(c)
            i += 1
    return tokens


def es_operando(token):
    return token not in ('(', ')', '|', '*', '+', '?', '·')


def puede_terminar(token):
    # despues de estos tokens puede empezar una concatenacion
    return es_operando(token) or token in (')', '*', '+', '?')


def puede_iniciar(token):
    return es_operando(token) or token == '('


def insertar_concatenacion(tokens):
    resultado = []
    for i, tok in enumerate(tokens):
        resultado.append(tok)
        if i + 1 < len(tokens):
            siguiente = tokens[i + 1]
            if puede_terminar(tok) and puede_iniciar(siguiente):
                resultado.append('·')
    return resultado


def shunting_yard(tokens):
    salida = []
    pila = []
    pasos = []

    for tok in tokens:
        if es_operando(tok):
            salida.append(tok)
            pasos.append(f"'{tok}' operando -> a la salida | Salida: {' '.join(salida)} | Pila: {pila}")

        elif tok == '(':
            pila.append(tok)
            pasos.append(f"'{tok}' -> se apila | Pila: {pila}")

        elif tok == ')':
            while pila and pila[-1] != '(':
                salida.append(pila.pop())
            if pila:
                pila.pop()  # descarta el '('
            pasos.append(f"')' -> desapila hasta '(' | Salida: {' '.join(salida)} | Pila: {pila}")

        else:  # operador: |, ·, *, +, ?
            while pila and pila[-1] != '(' and PRECEDENCIA.get(pila[-1], 0) >= PRECEDENCIA[tok]:
                salida.append(pila.pop())
            pila.append(tok)
            pasos.append(f"'{tok}' -> se apila (tras sacar mayor/igual precedencia) | Salida: {' '.join(salida)} | Pila: {pila}")

    while pila:
        salida.append(pila.pop())
    pasos.append(f"Fin -> se vacia la pila | Salida final: {' '.join(salida)}")

    return salida, pasos


def expandir_extensiones(postfix):
    """
    Convierte las extensiones + y ? a su forma basica (solo |, · y *):
    a+  ->  a a *  ·      (uno o mas = a concatenado con a*)
    a?  ->  a ε |         (cero o uno = a o vacio)
    Se recorre el postfix como si se evaluara, pero en vez de valores
    se manejan sub-listas de tokens.
    """
    pila = []
    for tok in postfix:
        if tok == '*':
            a = pila.pop()
            pila.append(a + ['*'])
        elif tok == '+':
            a = pila.pop()
            pila.append(a + a + ['*', '·'])
        elif tok == '?':
            a = pila.pop()
            pila.append(a + ['ε', '|'])
        elif tok == '·':
            b = pila.pop()
            a = pila.pop()
            pila.append(a + b + ['·'])
        elif tok == '|':
            b = pila.pop()
            a = pila.pop()
            pila.append(a + b + ['|'])
        else:
            pila.append([tok])
    return pila[0] if pila else []


def procesar_archivo(ruta):
    with open(ruta, "r", encoding="utf-8") as f:
        lineas = [l.strip() for l in f if l.strip()]

    for n, expr in enumerate(lineas, start=1):
        print("=" * 70)
        print(f"Linea {n}: {expr}")
        print("-" * 70)

        tokens = tokenizar(expr)
        tokens = insertar_concatenacion(tokens)
        postfix_bruto, pasos = shunting_yard(tokens)

        for paso in pasos:
            print(paso)

        print("-" * 70)
        postfix_final = expandir_extensiones(postfix_bruto)
        print(f"Postfix final (con + y ? expandidos): {' '.join(postfix_final)}")
        print()


if __name__ == "__main__":
    procesar_archivo("expresiones.txt")