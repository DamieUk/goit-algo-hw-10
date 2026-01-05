from pulp import LpMaximize, LpProblem, LpStatus, LpVariable, value


def main() -> None:
    model = LpProblem("drinks", LpMaximize)

    lemonade = LpVariable("lemonade", lowBound=0, cat="Integer")
    juice = LpVariable("juice", lowBound=0, cat="Integer")

    model += 2 * lemonade + juice <= 100, "water"
    model += lemonade <= 50, "sugar"
    model += lemonade <= 30, "lemon_juice"
    model += 2 * juice <= 40, "puree"

    model += lemonade + juice

    model.solve()

    print("Status:", LpStatus[model.status])
    print("Lemonade:", int(lemonade.value()))
    print("Fruit juice:", int(juice.value()))
    print("Total:", int(value(model.objective)))


if __name__ == "__main__":
    main()
