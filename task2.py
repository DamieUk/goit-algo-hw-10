import random


def f(x):
    return x * x


def monte_carlo(a, b, samples):
    total = 0
    for _ in range(samples):
        xr = random.uniform(a, b)
        total += f(xr)
    return (b - a) * (total / samples)


def main():
    a = 0
    b = 2
    samples = 100000

    mc = monte_carlo(a, b, samples)
    analytic = (b ** 3 - a ** 3) / 3

    print("Monte Carlo:", mc)
    print("Analytic:", analytic)

    try:
        import scipy.integrate as spi

        res, err = spi.quad(f, a, b)
        print("quad:", res, err)
    except Exception:
        print("SciPy нема, quad не рахував")


if __name__ == "__main__":
    main()
