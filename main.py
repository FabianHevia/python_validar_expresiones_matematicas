'''

Dado un string como:

"((2+3)*(4-(5/2)))"

Debemos verificar si la expresión es válida sintácticamente en cuanto a:

- Paréntesis balanceados y en orden correcto
- Operadores en posiciones válidas
- No permitir cosas como:

- (()
- 2++3
- 5*/2
- )2+3(
- (3+)

Este ejercicio NO evalúa la expresión, solo valida la estructura.

'''

def validar_expresion(expr: str) -> bool:
    operadores = set("+-*/")
    digitos = set("0123456789")
    stack = []

    ultimo = ""
    
    for char in expr:

        # Valida el parentesis

        if char == "(":
            stack.append(char)
        elif char == ")":
            if not stack:
                return False
            stack.pop()


        # Valida operadores

        if char in operadores:


            # Validar que no existan dos operadores seguidos

            if ultimo in operadores or ultimo == "(" or ultimo == "":
                return False
        

        # Validar que no empiece con operador

        if char in operadores and ultimo == "":
            return False
        

        # Validar que no existan parentesis vacíos

        if char == ")" and ultimo == "(":
            return False

        ultimo = char


    # Validar que los parentesis deben queden balanceados

    if stack:
        return False
    

    # Validar que no termine con operador
    if ultimo in operadores:
        return False

    return True


# Pruebas para probar el código

expresiones = [
    "((2+3)*(4-(5/2)))", # valida
    "(3+)",              # inválida
    "2++3",              # inválida
    "((3*3)",            # inválida
    "3*(2+5)/7",         # valida
    "()3+5",             # inválida
    "(2+3)*(4/(1+1))",   # valida
]

for e in expresiones:
    print(e, "=>", validar_expresion(e))