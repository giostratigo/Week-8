import matplotlib.pyplot as plt


def display_line(x_values, y_values):
    # Connect the points in the order they appear in the lists.
    plt.plot(x_values, y_values)
    plt.show()


def run_task1():
    # Each y value is the square of its corresponding x value.
    x_values = [1, 2, 3, 4, 5]
    y_values = [1, 4, 9, 16, 25]
    display_line(x_values, y_values)


if __name__ == "__main__":
    run_task1()