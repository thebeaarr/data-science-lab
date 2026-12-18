from load_csv import load
import pandas as pd
import matplotlib.pyplot as plt


def display(s: pd.Series):
    """Plot a country's life expectancy over the years."""
    plt.plot(s.index.astype(int), s.values, label="Morocco")
    plt.xticks(range(1800, 2101, 40))
    plt.legend()
    plt.title("Morocco life expectancy Projections")
    plt.xlabel("Year")
    plt.ylabel("Life expectancy")

    plt.show()


def main():
    """Load the dataset and display Morocco's life expectancy."""
    df = load("life_expectancy_years.csv")
    if df is None:
        return
    df = df.set_index("country")
    s = df.loc["Morocco"]
    display(s)


if __name__ == "__main__":
    main()
