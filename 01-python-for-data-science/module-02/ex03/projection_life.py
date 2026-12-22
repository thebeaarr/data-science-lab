import matplotlib.pyplot as plt
import numpy as np
from load_csv import load


def to_number(value):
    """Convert values like '1.5k' or '2M' to float."""
    if isinstance(value, str):
        value = value.strip()
        factors = {"k": 1e3, "M": 1e6, "B": 1e9}
        if value and value[-1] in factors:
            return float(value[:-1]) * factors[value[-1]]
    return float(value)


def main():
    """Plot life expectancy vs GDP per capita for the year 1900."""
    try:
        life = load("life_expectancy_years.csv")
        gdp = load("income_per_person_gdppercapita_ppp_inflation_adjusted.csv")
        if life is None or gdp is None:
            return

        life_1900 = life[["country", "1900"]].rename(columns={"1900": "life"})
        gdp_1900 = gdp[["country", "1900"]].rename(columns={"1900": "gdp"})
        data = life_1900.merge(gdp_1900, on="country").dropna()
        data["gdp"] = data["gdp"].apply(to_number)
        data["life"] = data["life"].apply(to_number)

        plt.scatter(data["gdp"], data["life"], alpha=0.7, label="Countries")
        plt.xscale("log")
        plt.title("1900")
        plt.xlabel("Gross domestic product")
        plt.ylabel("Life Expectancy")
        plt.legend()
        plt.show()

        r = np.corrcoef(np.log10(data["gdp"]), data["life"])[0, 1]
        print(f"Correlation (life vs log GDP): {r:.3f}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
