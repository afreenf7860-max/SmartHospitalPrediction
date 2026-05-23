import pandas as pd


def load_data():

    df = pd.read_csv(
        "data/raw/hospital_data.csv"
    )

    return df


def clean_data(df):

    df.drop_duplicates(
        inplace=True
    )

    df.dropna(
        inplace=True
    )

    return df


if __name__=="__main__":

    data=load_data()

    clean=clean_data(data)

    clean.to_csv(

        "data/processed/cleaned_data.csv",
        index=False
    )

    print(
        "Data cleaned successfully"
    )