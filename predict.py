import math
import json

from colors import *


def get_thetas(filename = "thetas.json") :
    try :
        with open(filename, "r") as f :
            data = json.load(f)
            return float(data["theta0"]), float(data["theta1"])
    except (FileNotFoundError, json.JSONDecodeError, KeyError, ValueError):
        return 0.0, 0.0

def estimate_price(mileage, theta0, theta1) :
    return theta0 + (theta1 * mileage)

def main() :
    theta0, theta1 = get_thetas()
    try :
        raw_input = input(f"{Cyan}Enter the mileage of the car : {Reset}")
        mileage = float(raw_input)
        if mileage < 0 or math.isnan(mileage) or math.isinf(mileage):
            print(f"{Red}Error : Mileage must be a valid positive number{Reset}")
            return
    except (ValueError, EOFError, KeyboardInterrupt) :
        print(f"{Red}Error : Invalid input, Please enter a valid number{Reset}")
        return

    price = estimate_price(mileage, theta0, theta1)
    print(f"{Purple}Estimated price for a car with {Yellow}{mileage}{Reset} km is : {Yellow}{price:.2f}{Reset}")


if __name__ == "__main__":
    main()
