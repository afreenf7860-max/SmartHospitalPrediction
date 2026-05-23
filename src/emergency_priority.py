def assign_priority(df):
    conditions = [
        df["Emergency_Cases"] >= 50,
        df["Emergency_Cases"] >= 30,
        df["Emergency_Cases"] >= 10
    ]

    choices = ["Critical", "High", "Medium"]

    df["Priority"] = "Low"
    df.loc[conditions[0], "Priority"] = choices[0]
    df.loc[conditions[1], "Priority"] = choices[1]
    df.loc[conditions[2], "Priority"] = choices[2]

    return df