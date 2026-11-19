import numpy as np
from michigrad.engine import Value

rng = np.random.default_rng(42)


def peso():
    return Value(float(rng.uniform(-1, 1)))


# Cada neurona oculta tiene dos pesos propios y un sesgo.
w00, w01, b0 = peso(), peso(), Value(0.0)
w10, w11, b1 = peso(), peso(), Value(0.0)

# La neurona de salida recibe h0 y h1.
v0, v1, b_salida = peso(), peso(), Value(0.0)


def relu(z):
    return z if z.data > 0 else z * 0.0


def red(x0, x1):
    x0, x1 = Value(x0), Value(x1)

    h0 = relu(x0 * w00 + x1 * w01 + b0)
    h1 = relu(x0 * w10 + x1 * w11 + b1)

    return h0 * v0 + h1 * v1 + b_salida


if __name__ == "__main__":
    print(red(0.0, 1.0).data)