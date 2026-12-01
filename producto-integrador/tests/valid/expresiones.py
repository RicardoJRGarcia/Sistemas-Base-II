# Código Python generado automáticamente desde COBOL (EXPRESIONES)

# WORKING-STORAGE SECTION
RES = 0

# PROCEDURE DIVISION
RES = int((2 + (3 * 4)))
print('"Sin parentesis: "', RES)
RES = int(((2 + 3) * 4))
print('"Con parentesis: "', RES)
