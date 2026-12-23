
def f(x: float) -> float:
    return x ** 3 - x - 2


def bisection(a: float, b: float, eps: float) -> float:

    if f(a) * f(b) > 0:
        raise ValueError("На концах отрезка функция имеет одинаковые знаки — корень не гарантирован.")

    while (b - a) / 2 > eps:
        mid = (a + b) / 2
        if f(a) * f(mid) < 0:
            b = mid
        else:
            a = mid
    return (a + b) / 2


def main() -> None:
    a = 1.0
    b = 2.0
    eps = 0.0001

    root = bisection(a, b, eps)
    print(f"Отрезок: [{a}; {b}]")
    print(f"Точность: {eps}")
    print(f"Приближённый корень: {root:.6f}")
    print(f"Проверка f(root) = {f(root):.8f}")


if __name__ == "__main__":
    main()
