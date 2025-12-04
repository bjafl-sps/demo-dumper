"""Pandas basic operations example script.

This script demonstrates loading a CSV file into a pandas DataFrame,
fixing data types, performing grouping and aggregation, handling missing values,
filtering data, and plotting results.
It is structured into multiple parts, each showcasing different pandas functionalities.

Requires:
- pandas
- matplotlib

Notes:
- The CSV file 'data.csv' should be located in the same directory as this script.
"""
from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd
from pandas import DataFrame, Series
from pathlib import Path

# Gets path relative to this script file
# Handles cases where script is run from different working directories
FILE_PATH = Path(__file__).parent / "data.csv"

print(f"Data file path: {FILE_PATH}")

# Helper functions

def print_header(title: str, lvl: int = 1) -> None:
    """Helper function to print headers with different formatting."""
    print()
    prompt_width = len(title)
    if lvl == 0:
        print("=" * (prompt_width + 4))
        print(f"| {title:^{prompt_width}} |")
        print("=" * (prompt_width + 4))
    elif lvl == 1:
        print("*" * prompt_width)
        print(title)
        print("*" * prompt_width)
    else:
        print(title)
        print("-" * prompt_width)
    print()


def print_part_header(part_num: int) -> None:
    """Helper function to print part headers."""
    print_header(f"Part {part_num}", lvl=0)


def input_confirm(prompt: str, defaultYes: bool = True) -> bool:
    """Helper function to get yes/no confirmation from user."""
    options_prompt = "[Y/n]" if defaultYes else "[y/N]"
    response = input(f"{prompt} {options_prompt} ")
    if not response:
        return defaultYes
    return response.lower() in ("y", "yes")


def load_df_simple():
    """Helper function to load dataframe without fixing data types."""
    df = pd.read_csv(FILE_PATH)
    return df


def load_df_with_dtypes():
    """Helper function to load dataframe with correct data types."""
    # Better approach to fix data types
    # -> Use args in read_csv function
    df = pd.read_csv(
        FILE_PATH,
        delimiter=",",  # Not needed, default is ',' - but needed for other delims like ';'
        parse_dates=["Production Date"],
        date_format="%m/%d/%Y",
        converters={
            "Volume": lambda v: int(v.replace(",", "")),
            "Commodity": lambda c: c.split(" ")[
                0
            ],  # Keep only first word, for easier referencing later
            # Another option is to recode categories as numbers,
            # like 0 for oil and 1 for gas.
        },

        # Set data types for columns. Some are handled by parse_dates and converters above.
        #
        # Below we use the pandas datatype for strings, pd.StringDtype(), which is better
        # more optimized than the generic python 'object' str type. It also handles missing 
        # values a bit better. There is nothing wrong with just using str, but this gives
        # a bit more explicit control and may boost performance.
        #
        # Note that 'Commodity' have 'str' data type from converter above, which will show
        # as 'object' in dtypes, as you will see in the console output.
        dtype={
            # Date handled by parse_dates above
            "Land Class": pd.StringDtype(),
            "Land Category": pd.StringDtype(),
            "State": pd.StringDtype(),
            "County": pd.StringDtype(), 
            "FIPS Code": pd.StringDtype(),  # Keep leading zeros (can also use int, which may be more efficient, but then leading zeros are lost)
            "Offshore Region": pd.StringDtype(),
            # Commodity handled by converter above,
            "Disposition Code": int,  # Here we've opted for int, dropping leading zeros
            "Disposition Description": pd.StringDtype(),
            # Volume handled by converter above
        },
    )
    return df


# Example operations (part1 to part8)


def part1(df: DataFrame):
    """Load dataframe and show initial overview."""
    print_part_header(1)

    # Dataframe overview
    print_header("Dataset overview:")
    print_header("Head:", lvl=2)
    print(df.head())
    print_header("Columns:", lvl=2)
    print(df.columns.to_list())
    print_header("Data Types:", lvl=2)
    print(df.dtypes)

    # Fix data types
    df["Production Date"] = pd.to_datetime(df["Production Date"], format="%m/%d/%Y")
    df["Volume"] = df["Volume"].apply(lambda v: v.replace(",", "")).astype(int)
    df["Commodity"] = df["Commodity"].apply(lambda c: c.split(" ")[0]).astype(str)

    print_header("Fixed Data Types:")
    print_header("Head:", lvl=2)
    print(df.head())
    print_header("Data Types:", lvl=2)
    print(df.dtypes)


def part2(df: DataFrame):
    """Load dataframe with correct data types and show overview."""
    print_part_header(2)

    print_header("Dataset loaded with correct data types:")
    print_header("Head:", lvl=2)
    print(df.head())
    print_header("Data Types:", lvl=2)
    print(df.dtypes)


# Example operations


def part3(df: DataFrame):
    """Show total Volume by Commodity."""
    print_part_header(3)

    ## Pick columns Commodity and Volume
    df_commodity_volume = df[["Commodity", "Volume"]]

    ## Group by Commodity and sum Volume
    df_commodity_grouped = df_commodity_volume.groupby("Commodity")
    df_commodity_sum = df_commodity_grouped.agg("sum")

    print_header("Total Volume by Commodity:")
    print(df_commodity_sum)


def part4(df: DataFrame):
    """Explore County column - unique values and total Volume by County."""
    print_part_header(4)
    ## Check unique county values
    unique_counties = df["County"].unique()
    print_header("Unique counties:")
    print(unique_counties.tolist())

    ## Group by County and sum Volume
    df_county_grouped = df.groupby("County")
    df_county_volume_sum = df_county_grouped.agg({"Volume": "sum"})
    ### Sort by Volume descending
    df_county_volume_sum = df_county_volume_sum.sort_values(
        by="Volume", ascending=False
    )

    print_header("Total Volume by County:")
    print(df_county_volume_sum)


def part5(df: DataFrame):
    """Handle missing values (NaN) in County column."""
    print_part_header(5)

    # NOTE: we did not handle missing values (NaN) in 'County' column above.
    # Data from counties with NaN was simply ignored in the groupby operation.
    # This should be handled explicitly depending on the use case.

    # Example how to drop rows with NaN in 'County' column
    # We will fill missing values instead, see below
    df_county_no_nan = df.dropna(subset=["County"])

    ## Fill NaN in 'County' column with 'not applicable' and group again:
    df_county_filled = df.copy()
    df_county_filled["County"] = df_county_filled["County"].fillna("not applicable")
    df_county_filled_grouped = df_county_filled.groupby("County")
    df_county_filled_sum = df_county_filled_grouped.agg({"Volume": "sum"})
    df_county_filled_sum = df_county_filled_sum.sort_values(
        by="Volume", ascending=False
    )
    print_header("Total Volume by County (with NaN filled as 'not applicable'):")
    print(df_county_filled_sum)


def part6(df: DataFrame):
    """Filter dataframe for specific conditions."""
    print_part_header(6)

    ## Filter for Commodity 'Gas' between 2018 and 2020
    df_gas_filtered = df[df["Commodity"] == "Gas"]
    production_dates: Series[pd.Timestamp] = df_gas_filtered[
        "Production Date"
    ]  # Explicit type hint for clarity and to avoid pylance warning
    df_gas_filtered = df_gas_filtered[production_dates.dt.year.between(2018, 2020)]

    print_header("Gas production between 2018 and 2020:")
    print(df_gas_filtered)

    ## Filter - exclude states California 'CA' and Texas 'TX'
    ca_tx_mask = df["State"].isin(
        ["CA", "TX"]
    )  # Mask - True for rows with data from CA and TX
    df_exclude_states = df[~ca_tx_mask]  # Invert mask with ~ to exclude CA and TX

    print_header("Data excluding California (CA) and Texas (TX):")
    print(df_exclude_states)


def part7(df: DataFrame):
    """Get top 20 Counties by total Volume."""
    print_part_header(7)

    # Group by County and sum Volume
    df_county_grouped = df.groupby("County")
    df_county_volume_sum = df_county_grouped.agg({"Volume": "sum"})
    # Sort by Volume descending
    df_county_volume_sum = df_county_volume_sum.sort_values(
        by="Volume", ascending=False
    )
    df_county_top20 = df_county_volume_sum.head(
        20
    )  # First 20 rows, since sorted descending by Volume

    # Print results
    print_header("Top 20 Counties by Total Volume:")
    print(df_county_top20)


def part8(df: DataFrame):
    """Plot bar chart for Top 20 Counties by total Volume."""
    # Repeating steps from part7
    df_county_grouped = df.groupby("County")
    df_county_volume_sum = df_county_grouped.agg({"Volume": "sum"})
    df_county_volume_sum = df_county_volume_sum.sort_values(
        by="Volume", ascending=False
    )
    df_county_top20 = df_county_volume_sum.head(20)

    # Plot bar chart
    df_county_top20.plot.bar(
        y="Volume",
        title="Top 20 Counties by Total Volume",
        xlabel="County",
        ylabel="Total Volume",
        legend=False,
        figsize=(10, 6),
    )
    plt.tight_layout()
    plt.show()


PARTS = {
    1: part1,
    2: part2,
    3: part3,
    4: part4,
    5: part5,
    6: part6,
    7: part7,
    8: part8,
}


class UserAbortError(RuntimeError):
    """Custom error to indicate user aborted execution."""

    pass


def loop_parts(start_at: int, df_with_dtypes: DataFrame):
    """Loop through parts from start_at to the end, with user confirmation."""
    for part_num in range(start_at, len(PARTS) + 1):
        if part_num > start_at and not input_confirm(f"\nContinue to Part {part_num}?"):
            raise UserAbortError

        if part_num == 1:
            df_simple = load_df_simple()  # Only needed for part 1
            PARTS[part_num](df_simple)
        else:
            if part_num == 8 and not input_confirm(
                "\nShow bar plot for Top 20 Counties by Total Volume?"
            ):
                # Extra confirmation to open plot window
                print("\nSkipping plot...")
                continue
            PARTS[part_num](df_with_dtypes)


def main():
    """Main function to run the pandas examples."""
    print_header("Pandas DataFrame Examples", lvl=0)
    num = input("Press enter to continue, or input number to jump to part: ")
    if num.strip().isdigit():
        part_to_run = int(num.strip())
    else:
        part_to_run = 1

    print("\nLoading dataframe to memory... ", end="")
    df_with_dtypes = load_df_with_dtypes()
    print("Done.")

    try:
        loop_parts(part_to_run, df_with_dtypes)
        print("\nAll parts completed! Goodbye!")
    except UserAbortError:
        print("\nUser cancelled execution. Exiting...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExecution interrupted by user. Exiting...")
    except Exception as e:
        print(f"\nAn unexpected error occurred:\n{e}")
        print("\nExiting...")
