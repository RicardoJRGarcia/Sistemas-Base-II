# Código Python generado automáticamente desde COBOL (ACUMDOBLE)

# WORKING-STORAGE SECTION
I = 0
TOPE = 0
ACUM = 0

# PROCEDURE DIVISION
I = int(0)
TOPE = int(4)
ACUM = int(0)
while not (I > TOPE):
    I += 1
    ACUM += I
    print('"Iteracion "', I, '" acumulado "', ACUM)
print('"Resultado: "', ACUM)
