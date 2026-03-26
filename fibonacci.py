# ============================================
# Proyecto: Quispe
# Archivo: fibonacci.py
# Rama: web1
# Descripción: Calcular la serie Fibonacci
# ============================================


def fibonacci(n):
    """Retorna la serie de Fibonacci hasta n términos"""
    if n <= 0:
        return []
    if n == 1:
        return [0]
    
    serie = [0, 1]
    for i in range(2, n):
        siguiente = serie[i-1] + serie[i-2]
        serie.append(siguiente)
    return serie


if __name__ == "__main__":

    print("=" * 40)
    print("  PROYECTO QUISPE - Serie Fibonacci")
    print("  Rama: web1")
    print("=" * 40)

    # Serie con 10 términos
    n = 10
    serie = fibonacci(n)

    print(f"\n✦ Serie Fibonacci ({n} términos):")
    print("  " + " -> ".join(str(x) for x in serie))

    print(f"\n✦ Detalle:")
    for i, valor in enumerate(serie):
        if i == 0:
            print(f"  F({i}) = {valor}")
        elif i == 1:
            print(f"  F({i}) = {valor}")
        else:
            print(f"  F({i}) = {serie[i-2]} + {serie[i-1]} = {valor}")

    print("\n" + "=" * 40)
