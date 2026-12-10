import matplotlib.pyplot as plt


def coordinate():
    # Convert each input to a number so decimal coordinates work too.
    x = float(input("Enter an x value: "))
    y = float(input("Enter a y value: "))
    return (x, y)


def path():
    print("Retrieving path...")
    x_values = []
    y_values = []

    # Matching positions in the two lists represent the same point.
    for _ in range(4):
        data = coordinate()
        x_values.append(data[0])
        y_values.append(data[1])

    return [x_values, y_values]


def run_task3():
    values = path()
    plt.plot(values[0], values[1], color="red", linestyle="--", marker="o")
    plt.xlabel("X coordinate")
    plt.ylabel("Y coordinate")
    plt.show()


if __name__ == "__main__":
    run_task3()