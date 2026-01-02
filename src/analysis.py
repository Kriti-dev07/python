def categorize(df):
    def tag(desc):
        desc = desc.lower()
        if "auto" in desc or "bus" in desc:
            return "Transport"
        elif "tea" in desc or "lunch" in desc:
            return "Food"
        return "Other"

    df["category"] = df["description"].apply(tag)
    return df
