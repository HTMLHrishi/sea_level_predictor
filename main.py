import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import linregress


def draw_plot():
    # Read data from file
    df = pd.read_csv("epa-sea-level.csv")

    fig, ax = plt.subplots(figsize=(12, 6))

    # Create scatter plot
    ax.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # First line of best fit: all historical data through 2050
    res_all = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    years_all = np.arange(df["Year"].min(), 2051)
    ax.plot(
        years_all,
        res_all.intercept + res_all.slope * years_all,
        label="Best Fit (All Years)",
    )

    # Second line of best fit: data from 2000 onward through 2050
    df_recent = df[df["Year"] >= 2000]
    res_recent = linregress(df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"])
    years_recent = np.arange(2000, 2051)
    ax.plot(
        years_recent,
        res_recent.intercept + res_recent.slope * years_recent,
        label="Best Fit (2000+)",
    )

    # Add labels and title
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")

    # Save plot and return fig for testing
    fig.savefig("sea_level_plot.png")
    return fig