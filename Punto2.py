from Punto1 import b0, b1, b_salida, red, v0, v1, w00, w01, w10, w11


if __name__ == "__main__":
    datos_xor = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
    parametros = [w00, w01, b0, w10, w11, b1, v0, v1, b_salida]
    tasa_aprendizaje = 0.1

    for epoca in range(2000):
        for parametro in parametros:
            parametro.grad = 0.0

        errores = [
            (red(x0, x1) - esperado) ** 2
            for x0, x1, esperado in datos_xor
        ]
        perdida = sum(errores) * (1 / len(datos_xor))

        if epoca % 500 == 0:
            print(f"Época {epoca:4d} | pérdida = {perdida.data:.6g}")

        perdida.backward()
        for parametro in parametros:
            parametro.data -= tasa_aprendizaje * parametro.grad

    for x0, x1, esperado in datos_xor:
        prediccion = red(x0, x1).data
        print(f"({x0}, {x1}) -> {prediccion:.6f} | esperado = {esperado}")
