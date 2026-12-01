# Código Python generado automáticamente desde COBOL (ACUMULADOR)

# WORKING-STORAGE SECTION
CONTADOR = 0
SUMA = 0

# PROCEDURE DIVISION
CONTADOR = int(0)
SUMA = int(0)
while not (CONTADOR > 4):
    CONTADOR += 1
    SUMA += CONTADOR
    print('"Contador: "', CONTADOR, '" Suma: "', SUMA)
