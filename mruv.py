import math

def resolver_mruv():
    print("=== Resolver Movimiento Rectilíneo Uniformemente Variado (MRUV) ===")
    print("Deja en blanco las variables que no conozcas.\n")

    def leer_input(texto):
        valor = input(texto)
        return float(valor) if valor else None

    # Entradas
    x0 = leer_input("Posición inicial x0 (m): ")
    x  = leer_input("Posición final x (m): ")
    v0 = leer_input("Velocidad inicial v0 (m/s): ")
    v  = leer_input("Velocidad final v (m/s): ")
    a  = leer_input("Aceleración a (m/s^2): ")
    t  = leer_input("Tiempo t (s): ")

    try:
        # Caso 1: posición con x0, v0, a, t
        if x is None and None not in (x0, v0, a, t):
            x = x0 + v0*t + 0.5*a*(t**2)

        # Caso 2: velocidad final con v0, a, t
        if v is None and None not in (v0, a, t):
            v = v0 + a*t

        # Caso 3: ecuación de Torricelli
        if v is None and None not in (v0, a, x, x0):
            v = math.sqrt(v0**2 + 2*a*(x - x0))

        # Caso 4: tiempo con v, v0, a
        if t is None and None not in (v, v0, a) and a != 0:
            t = (v - v0) / a

        # Caso 5: aceleración con v, v0, t
        if a is None and None not in (v, v0, t) and t != 0:
            a = (v - v0) / t

        # Caso 6: aceleración con x, x0, v0, t
        if a is None and None not in (x, x0, v0, t) and t != 0:
            a = 2 * (x - x0 - v0*t) / (t**2)

        # Caso 7: aceleración con v, v0, x, x0
        if a is None and None not in (v, v0, x, x0) and (x - x0) != 0:
            a = (v**2 - v0**2) / (2*(x - x0))

        # Mostrar resultados
        print("\n=== Resultados ===")
        if x is not None:  print(f"Posición final: x = {x:.2f} m")
        if v is not None:  print(f"Velocidad final: v = {v:.2f} m/s")
        if t is not None:  print(f"Tiempo: t = {t:.2f} s")
        if a is not None:  print(f"Aceleración: a = {a:.2f} m/s^2")

    except Exception as e:
        print("⚠️ No se puede resolver con los datos dados.", e)


if __name__ == "__main__":
    resolver_mruv()
