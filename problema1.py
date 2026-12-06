
# Programa para evaluar el compromiso de los clientes

# Funcion para clasificar el nivel de compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Matriz con los datos de los clientes
sesiones = [
    [101, 240, 12],
    [102, 45, 2],
    [103, 120, 5],
    [104, 200, 4],
    [105, 90, 10]
]


# Mostrar el informe de resultados
print("===================================")
print(" INFORME DE COMPROMISO DE CLIENTES")
print("===================================")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    resultado = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente,
          "- Clasificacion:", resultado)

print("===================================")
