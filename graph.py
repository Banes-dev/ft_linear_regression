import matplotlib.pyplot as plt

from train import get_data
from predict import get_thetas, estimate_price
from colors import *


def calculate_precision(mileages, prices, theta0, theta1) :
    m = len(mileages)
    predictions = [estimate_price(km, theta0, theta1) for km in mileages]
    mean_price = sum(prices) / m

    mae = sum(abs(pred - real) for pred, real in zip(predictions, prices)) / m
    ss_res = sum((real - pred) ** 2 for pred, real in zip(predictions, prices))
    ss_tot = sum((real - mean_price) ** 2 for real in prices)

    r2 = (1 - (ss_res / ss_tot)) * 100 if ss_tot != 0 else 0.0

    print(f"{Cyan}--- Model Evaluation ---{Reset}")
    print(f"{Purple}Accuracy (R² score)        : {Yellow}{r2:.2f} %{Reset}")
    print(f"{Purple}Mean Absolute Error (MAE)  : {Yellow}{mae:.2f}{Reset}")


def draw_regression_line(mileages, prices, theta0, theta1) :
    x_line = [min(mileages), max(mileages)]
    y_line = [estimate_price(x, theta0, theta1) for x in x_line]

    plt.figure(figsize=(10, 6))
    plt.scatter(mileages, prices, color="blue", label="Actual Data (data.csv)")
    plt.plot(x_line, y_line, color="red", linewidth=2, label="Linear Regression")
    plt.title("Car Price vs. Mileage")
    plt.xlabel("Mileage (km)")
    plt.ylabel("Price")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.show()


def main() :
    mileages, prices = get_data()
    if len(mileages) < 2 or len(mileages) != len(prices) :
        print(f"{Red}Error : Invalid or insufficient data in data.csv{Reset}")
        return

    theta0, theta1 = get_thetas()
    if theta0 == 0.0 and theta1 == 0.0 :
        print(f"{Red}Warning : Model seems untrained (thetas are 0.0){Reset}")

    calculate_precision(mileages, prices, theta0, theta1)
    draw_regression_line(mileages, prices, theta0, theta1)


if __name__ == "__main__" :
    main()
