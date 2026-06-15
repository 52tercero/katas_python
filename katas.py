import functools  # Módulo esencial para usar la función reduce()
from typing import List, Dict, Optional, Tuple, Any

# =============================================================================
# PROYECTO 3: KATAS PYTHON - ADMINISTRACIÓN DE SISTEMAS (ASIR)
# =============================================================================

# -----------------------------------------------------------------------------
# Kata 1: Frecuencias de letras en una cadena (sin contar espacios).
# -----------------------------------------------------------------------------
def frecuencia_letras(cadena: str) -> Dict[str, int]:
    """Devuelve un diccionario con la frecuencia de cada carácter (sin espacios)."""
    frecuencias: Dict[str, int] = {}
    for letra in cadena:
        if letra == " ":  # Ignoramos espacios para no falsear la estadística
            continue
        frecuencias[letra] = frecuencias.get(letra, 0) + 1
    return frecuencias


# -----------------------------------------------------------------------------
# Kata 2: Obtener el doble de cada valor usando map().
# -----------------------------------------------------------------------------
def doblar_valores(numeros: List[float]) -> List[float]:
    """Devuelve una nueva lista con cada valor multiplicado por 2."""
    return list(map(lambda x: x * 2, numeros))


# -----------------------------------------------------------------------------
# Kata 3: Filtrar palabras que contengan una palabra objetivo.
# -----------------------------------------------------------------------------
def buscar_palabra_objetivo(lista_palabras: List[str], objetivo: str) -> List[str]:
    """Filtra palabras que contienen la subcadena objetivo."""
    return [palabra for palabra in lista_palabras if objetivo in palabra]


# -----------------------------------------------------------------------------
# Kata 4: Diferencia entre los valores de dos listas usando map().
# -----------------------------------------------------------------------------
def diferencia_listas(lista1: List[float], lista2: List[float]) -> List[float]:
    """Resta elemento a elemento dos listas (se detiene en la más corta)."""
    return list(map(lambda x, y: x - y, lista1, lista2))


# -----------------------------------------------------------------------------
# Kata 5: Calcular media y determinar estado ("aprobado"/"suspenso").
# -----------------------------------------------------------------------------
def evaluar_rendimiento(notas: List[float], nota_aprobado: float = 5) -> Tuple[float, str]:
    if not notas:  # Hardening de script: si la lista viene vacía evitamos un ZeroDivisionError
        return (0, "suspenso")

    media = sum(notas) / len(notas)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return (media, estado)


# -----------------------------------------------------------------------------
# Kata 6: Factorial de un número de manera recursiva.
# -----------------------------------------------------------------------------
def factorial(n: int) -> int:
    # El caso base es sagrado en recursividad para no saturar el stack de memoria
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# -----------------------------------------------------------------------------
# Kata 7: Convertir lista de tuplas a lista de strings usando map().
# -----------------------------------------------------------------------------
def tuplas_a_strings(lista_tuplas: List[Tuple[Any, ...]]) -> List[str]:
    """Convierte cada tupla en una cadena concatenando sus elementos."""
    return list(map(lambda t: "".join(map(str, t)), lista_tuplas))


# -----------------------------------------------------------------------------
# Kata 8: Script de división interactiva con manejo de excepciones.
# -----------------------------------------------------------------------------
def programa_division():
    try:
        num1 = float(input("Introduce el primer número: "))
        num2 = float(input("Introduce el segundo número: "))
        resultado = num1 / num2
    except ValueError:
        # Captura si el usuario mete un string o un carácter extraño
        print("Error: Sanitización de entrada fallida. Debes introducir números.")
        print("La división NO fue exitosa.")
    except ZeroDivisionError:
        # Clásica excepción que tumbaría un script de monitorización
        print("Error: Division por cero detectada. Las leyes de la física lo prohíben.")
        print("La división NO fue exitosa.")
    else:
        print(f"Resultado: {resultado}")
        print("La división fue exitosa.")


# -----------------------------------------------------------------------------
# Kata 9: Filtrar mascotas prohibidas en España usando filter().
# -----------------------------------------------------------------------------
def filtrar_mascotas_prohibidas(lista_mascotas: List[str]) -> List[str]:
    """Filtra y devuelve las mascotas permitidas (excluye especies prohibidas)."""
    prohibidas = {p.lower() for p in ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]}
    return [m for m in lista_mascotas if m.lower() not in prohibidas]


# -----------------------------------------------------------------------------
# Kata 10: Calcular promedio lanzando excepción personalizada si está vacía.
# -----------------------------------------------------------------------------
class ListaVaciaError(Exception):
    """Excepción propia para el control de arrays/listas sin datos."""
    pass

def calcular_promedio_seguro(numeros):
    try:
        if not numeros:
            raise ListaVaciaError("Error crítico: No se pueden procesar cero elementos.")
        return sum(numeros) / len(numeros)
    except ListaVaciaError as e:
        print(f"Manejador de eventos: {e}")
        return None


# -----------------------------------------------------------------------------
# Kata 11: Validar edad por teclado con control de rangos del sistema.
# -----------------------------------------------------------------------------
def solicitar_edad():
    try:
        entrada = input("Por favor, introduce tu edad: ")
        edad = int(entrada)
        if edad < 0 or edad > 120:
            # Forzamos error si el dato es incoherente para un humano
            raise ValueError("Edad fuera del rango lógico (0-120).")
        print(f"Edad registrada correctamente: {edad} años.")
    except ValueError as e:
        print(f"Log de error: Entrada inválida -> {e}")


# -----------------------------------------------------------------------------
# Kata 12: Longitud de cada palabra en una frase usando map().
# -----------------------------------------------------------------------------
def longitud_palabras(frase):
    # .split() tokeniza la frase usando los espacios como delimitadores nativos
    return list(map(len, frase.split()))


# -----------------------------------------------------------------------------
# Kata 13: Conjunto de caracteres a tuplas (MAYUS, minus) sin duplicados con map().
# -----------------------------------------------------------------------------
def tuplas_mayus_minus(caracteres):
    # Pasar los datos por set() limpia los duplicados de forma eficiente (Complejidad O(N))
    caracteres_unicos = set(caracteres)
    return list(map(lambda c: (c.upper(), c.lower()), caracteres_unicos))


# -----------------------------------------------------------------------------
# Kata 14: Palabras que comiencen con una letra específica usando filter().
# -----------------------------------------------------------------------------
def palabras_por_inicial(lista_palabras, letra):
    # Normalizamos a minúsculas con .lower() para evitar fallos de Case-Sensitivity
    return list(filter(lambda p: p.lower().startswith(letra.lower()), lista_palabras))


# -----------------------------------------------------------------------------
# Kata 15: Función lambda que suma 3 a cada número de una lista.
# -----------------------------------------------------------------------------
sumar_tres_a_lista = lambda lista: list(map(lambda x: x + 3, lista))


# -----------------------------------------------------------------------------
# Kata 16: Filtrar palabras más largas que 'n' usando filter().
# -----------------------------------------------------------------------------
def filtrar_palabras_largas(texto, n):
    palabras = texto.split()
    return list(filter(lambda p: len(p) > n, palabras))


# -----------------------------------------------------------------------------
# Kata 17: Convertir lista de dígitos en número entero usando reduce().
# -----------------------------------------------------------------------------
def digitos_a_numero(lista_digitos: List[int]) -> int:
    """Convierte una lista de dígitos en el número entero correspondiente.

    Ej: [5,7,2] -> 572
    """
    if not lista_digitos:
        return 0
    return functools.reduce(lambda ac, digito: ac * 10 + digito, lista_digitos)


# -----------------------------------------------------------------------------
# Kata 18: Filtrar estudiantes con nota >= 90 usando filter() sobre diccionarios.
# -----------------------------------------------------------------------------
def filtrar_estudiantes_excelentes():
    estudiantes = [
        {"nombre": "Ana", "edad": 20, "calificacion": 95},
        {"nombre": "Carlos", "edad": 22, "calificacion": 88},
        {"nombre": "Beatriz", "edad": 21, "calificacion": 91},
        {"nombre": "David", "edad": 19, "calificacion": 65}
    ]
    return list(filter(lambda e: e["calificacion"] >= 90, estudiantes))


# -----------------------------------------------------------------------------
# Kata 19: Función lambda para filtrar números impares.
# -----------------------------------------------------------------------------
filtrar_impares = lambda lista: list(filter(lambda x: x % 2 != 0, lista))


# -----------------------------------------------------------------------------
# Kata 20: Extraer solo los valores de tipo int usando filter().
# -----------------------------------------------------------------------------
def extraer_enteros(lista_mixta):
    # En Python, bool hereda de int, por lo que True/False darían True en isinstance.
    # Añadimos la doble comprobación para blindar el tipado de verdad.
    return list(filter(lambda x: isinstance(x, int) and not isinstance(x, bool), lista_mixta))


# -----------------------------------------------------------------------------
# Kata 21: Función lambda para calcular el cubo de un número.
# -----------------------------------------------------------------------------
calcular_cubo = lambda x: x ** 3


# -----------------------------------------------------------------------------
# Kata 22: Producto total de una lista numérica usando reduce().
# -----------------------------------------------------------------------------
def producto_total(lista_numeros):
    if not lista_numeros:
        return 0
    return functools.reduce(lambda x, y: x * y, lista_numeros)


# -----------------------------------------------------------------------------
# Kata 23: Concatenar lista de palabras usando reduce().
# -----------------------------------------------------------------------------
def concatenar_palabras(lista_palabras):
    if not lista_palabras:
        return ""
    return functools.reduce(lambda x, y: x + y, lista_palabras)


# -----------------------------------------------------------------------------
# Kata 24: Diferencia total acumulada en una lista usando reduce().
# -----------------------------------------------------------------------------
def diferencia_total(lista_numeros):
    if not lista_numeros:
        return 0
    return functools.reduce(lambda x, y: x - y, lista_numeros)


# -----------------------------------------------------------------------------
# Kata 25: Contar el número de caracteres de un string.
# -----------------------------------------------------------------------------
def contar_caracteres(cadena):
    return len(cadena)


# -----------------------------------------------------------------------------
# Kata 26: Función lambda para calcular el resto de una división (Módulo).
# -----------------------------------------------------------------------------
calcular_resto = lambda a, b: a % b


# -----------------------------------------------------------------------------
# Kata 27: Calcular promedio de una lista de números.
# -----------------------------------------------------------------------------
def calcular_promedio(numeros):
    if not numeros:
        return 0
    return sum(numeros) / len(numeros)


# -----------------------------------------------------------------------------
# Kata 28: Buscar y devolver el primer elemento duplicado.
# -----------------------------------------------------------------------------
def primer_duplicado(lista):
    vistos = set()  # Buscar elementos en un set() tiene coste constante O(1). Muy óptimo.
    for elemento in lista:
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    return None


# -----------------------------------------------------------------------------
# Kata 29: Enmascarar cadena (ocultar caracteres excepto los últimos 4).
# -----------------------------------------------------------------------------
def enmascarar_cadena(variable):
    cadena = str(variable)
    if len(cadena) <= 4:
        return cadena
    # Replicamos el carácter '#' y concatenamos los últimos 4 usando slicing
    return "#" * (len(cadena) - 4) + cadena[-4:]


# -----------------------------------------------------------------------------
# Kata 30: Determinar si dos palabras son anagramas.
# -----------------------------------------------------------------------------
def son_anagramas(palabra1, palabra2):
    p1 = palabra1.replace(" ", "").lower()
    p2 = palabra2.replace(" ", "").lower()
    # Si al ordenar alfabéticamente sus letras el resultado es idéntico, son anagramas
    return sorted(p1) == sorted(p2)


# -----------------------------------------------------------------------------
# Kata 31: Buscar nombre en una lista dinámica (lanza excepción si falla).
# -----------------------------------------------------------------------------
def buscar_nombre_usuario():
    entrada = input("Introduce nombres separados por comas: ")
    lista_nombres = [nombre.strip() for nombre in entrada.split(",")]
    busqueda = input("¿Qué nombre deseas buscar?: ").strip()
    
    try:
        if busqueda in lista_nombres:
            print(f"¡El nombre '{busqueda}' fue encontrado en la lista!")
        else:
            # Usamos KeyError para reflejar que la "clave" o elemento no existe
            raise KeyError(f"El nombre '{busqueda}' no se encuentra en la base de datos.")
    except KeyError as error:
        print(f"Excepción controlada: {error}")


# -----------------------------------------------------------------------------
# Kata 32: Buscar puesto de un empleado en una base de datos simulada.
# -----------------------------------------------------------------------------
def buscar_empleado(nombre_completo, lista_empleados):
    for empleado in lista_empleados:
        if empleado["nombre"].lower() == nombre_completo.lower():
            return empleado["puesto"]
    return "La persona no trabaja aquí."


# -----------------------------------------------------------------------------
# Kata 33: Función lambda que suma elementos correspondientes de dos listas.
# -----------------------------------------------------------------------------
sumar_listas_correspondientes = lambda l1, l2: list(map(lambda x, y: x + y, l1, l2))


# -----------------------------------------------------------------------------
# Kata 34: Clase Árbol (Estructuras de datos personalizadas)
# -----------------------------------------------------------------------------
class Arbol:
    def __init__(self):
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        # List comprehension para actualizar el estado de todo el array en paralelo
        self.ramas = [rama + 1 for rama in self.ramas]

    def quitar_rama(self, posicion):
        # Validación de índice seguro para evitar que rompa por IndexError
        if 0 <= posicion < len(self.ramas):
            self.ramas.pop(posicion)
        else:
            print(f"Error de direccionamiento: No hay rama en la posición {posicion}.")

    def info_arbol(self):
        return {
            "longitud_tronco": self.tronco,
            "numero_ramas": len(self.ramas),
            "longitudes_ramas": self.ramas
        }

def _demo_kata_34():
    print("--- TEST RUN KATA 34 (CLASE ARBOL) ---")
    mi_arbol = Arbol()
    mi_arbol.crecer_tronco()
    mi_arbol.nueva_rama()
    mi_arbol.crecer_ramas()
    mi_arbol.nueva_rama()
    mi_arbol.nueva_rama()
    mi_arbol.quitar_rama(2)
    print(mi_arbol.info_arbol())
    print("-" * 40)


# -----------------------------------------------------------------------------
# Kata 35: Clase UsuarioBanco (Simulación de transacciones con control de errores)
# -----------------------------------------------------------------------------
class UsuarioBanco:
    """Representa a un usuario bancario con operaciones básicas.

    Attributes:
        nombre: Nombre del usuario.
        saldo: Saldo actual (float).
        cuenta_corriente: Indicador booleano si tiene cuenta corriente.
    """
    def __init__(self, nombre: str, saldo: float, cuenta_corriente: bool = True) -> None:
        self.nombre: str = nombre
        self.saldo: float = saldo
        self.cuenta_corriente: bool = cuenta_corriente

    def agregar_dinero(self, cantidad: float) -> None:
        self.saldo += cantidad

    def retirar_dinero(self, cantidad: float) -> None:
        if cantidad > self.saldo:
            # Validamos fondos para evitar saldos negativos inesperados
            raise ValueError(f"Transacción denegada. Fondos insuficientes para {self.nombre}.")
        self.saldo -= cantidad

    def transferir_dinero(self, otro_usuario: 'UsuarioBanco', cantidad: float) -> None:
        try:
            # Retiramos del emisor (self); si no hay dinero, salta la excepción aquí
            # y se evita completar la transferencia.
            self.retirar_dinero(cantidad)
            otro_usuario.agregar_dinero(cantidad)
            print(f"LOG: Transferencia OK -> {cantidad} unidades de {self.nombre} a {otro_usuario.nombre}.")
        except ValueError as e:
            print(f"LOG ERROR: Transferencia fallida -> {e}")

def _demo_kata_35():
    print("--- TEST RUN KATA 35 (CLASE BANCO) ---")
    alicia = UsuarioBanco("Alicia", 100, cuenta_corriente=True)
    bob = UsuarioBanco("Bob", 50, cuenta_corriente=True)
    bob.agregar_dinero(20)
    # Intentamos transferir desde Bob hacia Alicia; Bob tiene 70, por eso debe fallar al pedir 80
    bob.transferir_dinero(alicia, 80)  # Debería dar error controlado porque Bob solo tiene 70
    alicia.retirar_dinero(50)
    print(f"Estado final -> Alicia: {alicia.saldo} | Bob: {bob.saldo}")
    print("-" * 40)


# -----------------------------------------------------------------------------
# Kata 36: Función procesar_texto con argumentos variables (*args).
# -----------------------------------------------------------------------------
def contar_palabras(texto: str) -> Dict[str, int]:
    """Cuenta la frecuencia de cada palabra en un texto."""
    frecuencias: Dict[str, int] = {}
    for p in texto.split():
        frecuencias[p] = frecuencias.get(p, 0) + 1
    return frecuencias

def reemplazar_palabras(texto: str, palabra_original: str, palabra_nueva: str) -> str:
    """Reemplaza `palabra_original` por `palabra_nueva` en `texto`."""
    return texto.replace(palabra_original, palabra_nueva)

def eliminar_palabra(texto: str, palabra_a_eliminar: str) -> str:
    """Elimina todas las apariciones de `palabra_a_eliminar` en `texto` y limpia espacios dobles."""
    return texto.replace(palabra_a_eliminar, "").replace("  ", " ").strip()

def procesar_texto(texto: str, opcion: str, *args: str) -> Any:
    """Procesa `texto` según `opcion` ('contar'|'reemplazar'|'eliminar').

    - 'contar' -> devuelve dict de frecuencias
    - 'reemplazar' -> necesita (original, nuevo)
    - 'eliminar' -> necesita (palabra_a_eliminar,)
    """
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        if len(args) < 2:
            raise ValueError("Faltan argumentos para la opción 'reemplazar' (original, nuevo).")
        return reemplazar_palabras(texto, args[0], args[1])
    elif opcion == "eliminar":
        if len(args) < 1:
            raise ValueError("Faltan argumentos para la opción 'eliminar' (palabra_a_eliminar).")
        return eliminar_palabra(texto, args[0])
    else:
        return "Opción del sistema no soportada."

def _demo_kata_36():
    print("--- TEST RUN KATA 36 (PROCESAR TEXTO) ---")
    script_log = "syslog de python: error en python"
    print("Contar:", procesar_texto(script_log, "contar"))
    print("Reemplazar:", procesar_texto(script_log, "reemplazar", "python", "bash"))
    print("Eliminar:", procesar_texto(script_log, "eliminar", "error"))
    print("-" * 40)


# -----------------------------------------------------------------------------
# Kata 37: Clasificación horaria (Día / Tarde / Noche).
# -----------------------------------------------------------------------------
def clasificar_momento_dia():
    try:
        hora = int(input("Introduce la hora (0-23): "))
        if hora < 0 or hora > 23:
            print("Formato incorrecto. La hora debe estar en el rango 0-23.")
            return

        if 6 <= hora < 13:
            print("Es de día.")
        elif 13 <= hora < 21:
            print("Es de tarde.")
        else:
            print("Es de noche.")
    except ValueError:
        print("Error: Entrada no entera.")


# -----------------------------------------------------------------------------
# Kata 38: Mapeo de notas numéricas a formato cualitativo de actas.
# -----------------------------------------------------------------------------
def obtener_calificacion_texto(nota):
    if 0 <= nota <= 69:
        return "insuficiente"
    elif 70 <= nota <= 79:
        return "bien"
    elif 80 <= nota <= 89:
        return "muy bien"
    elif 90 <= nota <= 100:
        return "excelente"
    else:
        return "Valor fuera del rango de evaluación (0-100)"


# -----------------------------------------------------------------------------
# Kata 39: Cálculo de áreas geométricas pasando parámetros por tupla (datos).
# -----------------------------------------------------------------------------
def calcular_area_figura(figura, datos):
    figura = figura.lower()
    pi_const = 3.141592653589793
    
    if figura == "rectangulo":
        return datos[0] * datos[1]  # base * altura
    elif figura == "triangulo":
        return (datos[0] * datos[1]) / 2  # (base * altura) / 2
    elif figura == "circulo":
        return pi_const * (datos[0] ** 2)  # pi * r^2
    else:
        return "Figura no registrada en el script."


def _run_demos():
    _demo_kata_34()
    _demo_kata_35()
    _demo_kata_36()


if __name__ == "__main__":
    _run_demos()


# -----------------------------------------------------------------------------
# Kata 40: Algoritmo de pasarela de pago y aplicación de cupones de descuento.
# -----------------------------------------------------------------------------
def calcular_monto_compra():
    try:
        precio_original = float(input("Introduce el precio original del artículo: "))
        tiene_cupon = input("¿Tienes un cupón de descuento? (sí/no): ").strip().lower()
        
        precio_final = precio_original
        
        if tiene_cupon in ["sí", "si"]:
            valor_cupon = float(input("Introduce el valor del cupón de descuento: "))
            
            if valor_cupon > 0:
                precio_final = precio_original - valor_cupon
                if precio_final < 0:
                    precio_final = 0  # Control de balance: una compra nunca puede costar menos de 0
            else:
                print("Código de descuento no válido. El valor debe ser mayor a cero.")
        elif tiene_cupon == "no":
            print("Sin modificaciones de tarifa.")
        else:
            print("Entrada no reconocida. Procesando checkout sin descuento.")
            
        print(f"El precio final de la compra es: {precio_final:.2f}")
        
    except ValueError:
        print("Error en el parseo de datos de facturación. Introduce números válidos.")