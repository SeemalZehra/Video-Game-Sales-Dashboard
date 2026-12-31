
def apply_filters(
    df,
    genres,
    platforms,
    year_range,
    sales_range,
    search
):
    filtered = df[
        (df["Genre"].isin(genres)) &
        (df["Platform"].isin(platforms)) &
        (df["Year"].between(year_range[0], year_range[1])) &
        (df["Global_Sales"].between(sales_range[0], sales_range[1]))
    ]

    if search:
        filtered = filtered[
            filtered["Name"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    return filtered
