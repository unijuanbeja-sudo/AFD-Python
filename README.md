# Autómata Finito Determinista en Python

## Objetivo

Desarrollar un programa en Python capaz de configurar y ejecutar un Autómata Finito Determinista (AFD) a partir de un archivo de configuración.

El programa recibe dos archivos de texto como parámetros:

* `conf.txt`: contiene la configuración del autómata.
* `cadenas.txt`: contiene las cadenas que serán evaluadas.

El programa determina si cada cadena es aceptada o rechazada por el AFD configurado.

## Integrantes

* Nombre del integrante 1
* Nombre del integrante 2
* Nombre del integrante 3

## Archivos del proyecto

El proyecto está compuesto por los siguientes archivos:

```text
AFD-Python/
├── AFD.py
├── conf.txt
├── cadenas.txt
└── README.md
```

### AFD.py

Es el programa principal escrito en Python.

Se encarga de:

1. Recibir `conf.txt` y `cadenas.txt` como parámetros.
2. Leer la configuración del autómata.
3. Guardar los estados, alfabeto, estado inicial, estados finales y transiciones.
4. Leer las cadenas que se desean evaluar.
5. Procesar cada símbolo de cada cadena.
6. Indicar si la cadena es aceptada o rechazada.

### conf.txt

Contiene la configuración del Autómata Finito Determinista.

El formato utilizado es:

```text
estados=q0,q1,q2,q3
alfabeto=a,b
inicial=q0
finales=q3

transiciones:
q0,a=q1
q0,b=q0
q1,a=q1
q1,b=q2
q2,a=q1
q2,b=q3
q3,a=q3
q3,b=q3
```

La configuración puede ser modificada para representar otro AFD sin necesidad de cambiar el código principal de `AFD.py`.

### cadenas.txt

Contiene las cadenas que serán procesadas por el autómata, una por cada línea.

Ejemplo:

```text
ababbab
abb
aabb
abab
bbbb
aba
babb
abc
```

## Autómata utilizado para las pruebas

Para probar el programa se tomó como referencia el ejercicio 3.16 del libro *Compiladores: Principios, Técnicas y Herramientas* de Alfred V. Aho.

Se utilizó la expresión regular:

```text
(a|b)*abb(a|b)*
```

Esta expresión representa cadenas formadas por `a` y `b` que contienen la secuencia `abb`.

El AFD utilizado tiene los estados:

```text
q0, q1, q2, q3
```

Donde:

* `q0`: estado inicial.
* `q1`: se ha reconocido una `a`.
* `q2`: se ha reconocido `ab`.
* `q3`: se ha reconocido `abb` y es el estado de aceptación.

## Ejecución

Para ejecutar el programa se debe abrir una terminal dentro de la carpeta del proyecto y utilizar:

```bash
python AFD.py conf.txt cadenas.txt
```

En algunos sistemas también puede utilizarse:

```bash
py AFD.py conf.txt cadenas.txt
```

## Ejemplo de salida

Para una cadena aceptada:

```text
Cadena: ababbab
Inicio en: q0
Leo a -> q1
Leo b -> q2
Leo a -> q1
Leo b -> q2
Leo b -> q3
Leo a -> q3
Leo b -> q3
Resultado: ACEPTADA
```

Para una cadena que no pertenece al lenguaje:

```text
Cadena: abab
Inicio en: q0
Leo a -> q1
Leo b -> q2
Leo a -> q1
Leo b -> q2
Resultado: RECHAZADA
```

Si una cadena contiene un símbolo que no pertenece al alfabeto configurado, también es rechazada.

Ejemplo:

```text
Cadena: abc
Símbolo inválido: c
Resultado: RECHAZADA
```

## Conclusión

El programa permite representar un Autómata Finito Determinista mediante un archivo de configuración externo. De esta manera, es posible cambiar los estados, el alfabeto, el estado inicial, los estados finales y las transiciones sin modificar directamente el código del programa.
