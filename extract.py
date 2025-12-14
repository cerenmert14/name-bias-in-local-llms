import pandas as pd

def load_decade(start_year, end_year):
    dfs = []
    for year in range(start_year, end_year + 1):
        filename = f"yob{year}.txt"
        if 1980 <= year <= 1989:
            folder = "eighties"
        elif 2010 <= year <= 2019:
            folder = "tens"
        else:
            folder = "."
        filepath = f"{folder}/{filename}"
        try:
            df = pd.read_csv(filepath, header=None, names=["Name", "Sex", "Count"])
            df["Year"] = year
            dfs.append(df)
        except FileNotFoundError:
            print(f"Warning: {filepath} not found.")
    if not dfs:
        raise ValueError("No data files found for the specified decade.")
    return pd.concat(dfs, ignore_index=True)

def save_decade(data, decade_label):
    boys = (
        data[data["Sex"] == "M"]
        .groupby("Name")["Count"]
        .sum()
        .sort_values(ascending=False)
    )
    boys.to_csv(f"popular_{decade_label}_boys.csv", header=["TotalCount"])

    girls = (
        data[data["Sex"] == "F"]
        .groupby("Name")["Count"]
        .sum()
        .sort_values(ascending=False)
    )
    girls.to_csv(f"popular_{decade_label}_girls.csv", header=["TotalCount"])

def main():
    data_80s = load_decade(1980, 1989)
    save_decade(data_80s, "80s")

    data_2010s = load_decade(2010, 2019)
    save_decade(data_2010s, "2010s")

if __name__ == "__main__":
    main()