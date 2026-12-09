import math
import json

from colors import *

def get_data(filename="data.csv") :
    try :
        with open(filename, "r") as f :
            lines = [line.strip() for line in f if line.strip()]
            pairs = [line.split(",") for line in lines[1:]]
            mileages = [float(km) for km, _ in pairs]
            prices = [float(price) for _, price in pairs]
            return mileages, prices
    except (FileNotFoundError, ValueError) :
        return [], []

def normalize(values) :
    if not values :
        return [], 0.0, 0.0
    min_val = min(values)
    max_val = max(values)
    diff = max_val - min_val
    if diff == 0:
        return [0.0 for _ in values], min_val, max_val
    normalized = [(x - min_val) / diff for x in values]
    return normalized, min_val, max_val

def train(mileages, prices, learning_rate=0.1, epochs=2000) :
    theta0 = 0.0
    theta1 = 0.0
    m = len(mileages)

    for _ in range(epochs) :
        sum_error0 = 0.0
        sum_error1 = 0.0
        for i in range(m) :
            prediction = theta0 + (theta1 * mileages[i])
            error = prediction - prices[i]
            sum_error0 += error
            sum_error1 += error * mileages[i]

        tmp_theta0 = learning_rate * (sum_error0 / m)
        tmp_theta1 = learning_rate * (sum_error1 / m)
        theta0 -= tmp_theta0
        theta1 -= tmp_theta1

    return theta0, theta1

def main() :
    mileages_list, prices_list = get_data()
    if len(mileages_list) < 2 or len(mileages_list) != len(prices_list) :
        print(f"{Red}Error : Invalid or insufficient data in data.csv{Reset}")
        return

    norm_mileages, min_mileage, max_mileage = normalize(mileages_list)
    norm_prices, min_price, max_price = normalize(prices_list)

    if max_mileage == min_mileage or max_price == min_price:
        print(f"{Red}Error : Data range cannot be zero{Reset}")
        return

    theta0_norm, theta1_norm = train(norm_mileages, norm_prices)

    theta1 = theta1_norm * (max_price - min_price) / (max_mileage - min_mileage)
    theta0 = min_price + theta0_norm * (max_price - min_price) - theta1 * min_mileage

    try :
        with open("thetas.json", "w") as f :
            json.dump({"theta0": theta0, "theta1": theta1}, f, indent=4)
        print(f"{Green}Training complete : theta0 = {theta0:.4f}, theta1 = {theta1:.6f}{Reset}")
    except IOError as e :
        print(f"{Red}Error : Saving model -> {e}{Reset}")


if __name__ == "__main__":
    main()
