import sys

if len(sys.argv) != 3:
    print("Uso: python AFD.py conf.txt cadenas.txt")
    sys.exit()

archivo_configuracion = sys.argv[1]
archivo_cadenas = sys.argv[2]

with open(archivo_configuracion, "r") as archivo:
    lineas = archivo.readlines()

estados = []
alfabeto = []
estado_inicial = ""
estados_finales = []
transiciones = {}

leyendo_transiciones = False

for linea in lineas:
    linea = linea.strip()

    if linea == "":
        continue

    if linea.startswith("estados="):
        estados = linea.split("=")[1].split(",")

    elif linea.startswith("alfabeto="):
        alfabeto = linea.split("=")[1].split(",")

    elif linea.startswith("inicial="):
        estado_inicial = linea.split("=")[1]

    elif linea.startswith("finales="):
        estados_finales = linea.split("=")[1].split(",")

    elif linea == "transiciones:":
        leyendo_transiciones = True
    elif leyendo_transiciones:
        parte_izquierda, destino = linea.split("=")

        estado, simbolo = parte_izquierda.split(",")

        transiciones[(estado, simbolo)] = destino
print("Estados:", estados)
print("Alfabeto:", alfabeto)
print("Estado inicial:", estado_inicial)
print("Estados finales:", estados_finales)

print("Transiciones:", transiciones)

with open(archivo_cadenas, "r") as archivo:
    cadenas = archivo.readlines()

for cadena in cadenas:
    cadena = cadena.strip()

    estado_actual = estado_inicial

    print("\nCadena:", cadena)
    print("Inicio en:", estado_actual)

    cadena_valida = True

for simbolo in cadena:

    if simbolo not in alfabeto:
        print("Símbolo inválido:", simbolo)
        cadena_valida = False
        break

    estado_actual = transiciones[(estado_actual, simbolo)]
    print("Leo", simbolo, "->", estado_actual)
    
    if cadena_valida and estado_actual in estados_finales:
        print("Resultado: ACEPTADA")
    else:
        print("Resultado: RECHAZADA")