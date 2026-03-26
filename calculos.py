# ============================================
# Proyecto: Quispe
# Archivo: calculos.py
# Descripción: Multiplicación, suma de cuadrados y factorial
# ============================================


# --- 1. Multiplicación de 2 números ---
def multiplicacion(a, b):
    return a * b


# --- 2. Suma de cuadrados N=5 ---
def suma_cuadrados(n):
    suma = 0
    for i in range(1, n + 1):
        suma += i ** 2
    return suma


# --- 3. Factorial de un número ---
def factorial(n):
    if n < 0:
        return "Error: no existe factorial de números negativos"
    if n == 0 or n == 1:
        return 1
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado


# ============================================
# Ejecución principal
# ============================================
if __name__ == "__main__":

    print("=" * 40)
    print("  PROYECTO QUISPE - Ingeniería Web")
    print("=" * 40)

    # Multiplicación
    a, b = 7, 8
    print(f"\n✦ Multiplicación:")
    print(f"  {a} x {b} = {multiplicacion(a, b)}")

    # Suma de cuadrados
    N = 5
    resultado_sc = suma_cuadrados(N)
    detalle = " + ".join([f"{i}²" for i in range(1, N + 1)])
    print(f"\n✦ Suma de Cuadrados (N={N}):")
    print(f"  {detalle} = {resultado_sc}")

    # Factorial
    numero = 6
    resultado_f = factorial(numero)
    detalle_f = " x ".join([str(i) for i in range(1, numero + 1)])
    print(f"\n✦ Factorial:")
    print(f"  {numero}! = {detalle_f} = {resultado_f}")

    # Tabla de factoriales
    print(f"\n  Tabla de Factoriales (0 al 10):")
    for i in range(11):
        print(f"    {i}! = {factorial(i)}")

    print("\n" + "=" * 40)
