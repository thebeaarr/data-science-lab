from load_csv import load
import matplotlib.pyplot as plt
import pandas as pd


def convert_population(series: pd.Series) -> pd.Series:
    return series.str.replace("M", "", regex=False).astype(float)


def display(maroc: pd.Series, france: pd.Series):
    maroc = convert_population(maroc)
    france = convert_population(france)

    plt.plot(maroc.index.astype(int), maroc.values,
             label="Morocco", color="blue")
    plt.plot(france.index.astype(int), france.values,
             label="France", color="green")
    plt.xticks(range(1800, 2051, 40))
    plt.legend()
    plt.title("Population Projections")
    plt.xlabel("Year")
    plt.ylabel("Population (millions)")
    plt.show()


def main():
    df = load("population_total.csv")
    df = df.set_index("country")
    maroc = df.loc["Morocco"]
    france = df.loc["France"]
    display(maroc, france)


if __name__ == "__main__":
    main()
