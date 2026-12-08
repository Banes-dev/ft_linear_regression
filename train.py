import math

def get_data(filename="data.csv"):
    try :
        with open(filename, "r") as f:
            lines = [line.strip() for line in f if line.strip()]
            pairs = [line.split(",") for line in lines[1:]]
            mileages = [float(km) for km, _ in pairs]
            prices = [float(price) for _, price in pairs]
            return mileages, prices
    except (FileNotFoundError, ValueError) :
        return [], []


