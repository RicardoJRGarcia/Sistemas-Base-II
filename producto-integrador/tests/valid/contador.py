# Código Python generado automáticamente desde COBOL (CONTADORPASOS)

# WORKING-STORAGE SECTION
PASO = 0
LIMITE = 0
TOTAL = 0

# PROCEDURE DIVISION
PASO = int(0)
LIMITE = int(5)
TOTAL = int(0)
while not (PASO > LIMITE):
    PASO += 1
    TOTAL += PASO
    print('"Paso actual: "', PASO)
print('"Suma acumulada: "', TOTAL)
