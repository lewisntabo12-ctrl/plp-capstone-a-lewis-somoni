
import pandas as pd


def clean_retail_data(df):
    """
    Clean the UCI Online Retail dataset.

    Parameters:
        df (pd.DataFrame): Original raw retail dataset.

    Returns:
        clean_df (pd.DataFrame): Cleaned master dataset.
        cleaning_log (pd.DataFrame): Record of cleaning operations.
    """

    # --------------------------------------------------
    # 1. VALIDATE INPUT
    # --------------------------------------------------

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame")

    required_columns = [
        "InvoiceNo",
        "StockCode",
        "Description",
        "Quantity",
        "InvoiceDate",
        "UnitPrice",
        "CustomerID",
        "Country"
    ]

    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    clean_df = df.copy()
    cleaning_log = []

    # --------------------------------------------------
    # 2. REMOVE EXACT DUPLICATES
    # --------------------------------------------------

    duplicates_removed = int(clean_df.duplicated().sum())

    clean_df = clean_df.drop_duplicates().copy()

    cleaning_log.append({
        "Operation": "Duplicate removal",
        "Rows_Affected": duplicates_removed,
        "Details": "Removed exact duplicate rows, keeping first occurrence."
    })

    # --------------------------------------------------
    # 3. STANDARDISE TEXT COLUMNS
    # --------------------------------------------------

    text_columns = ["InvoiceNo", "StockCode", "Description", "Country"]

    whitespace_changes = 0

    for column in text_columns:
        # Convert non-missing values to strings FIRST
        clean_df[column] = clean_df[column].astype("string")

    # Then remove leading and trailing whitespace
    original_values = clean_df[column].copy()
    clean_df[column] = clean_df[column].str.strip()

    whitespace_changes += int(
        original_values.ne(clean_df[column]).fillna(False).sum()
    )

    cleaning_log.append({
    "Operation": "Text standardisation",
    "Rows_Affected": whitespace_changes,
    "Details": "Converted text fields to string and removed leading/trailing whitespace."
})

# 4. STANDARDISE DATA TYPES
    clean_df["Quantity"] = pd.to_numeric(
        clean_df["Quantity"], errors="coerce"
)

    clean_df["UnitPrice"] = pd.to_numeric(
        clean_df["UnitPrice"], errors="coerce"
)

    clean_df["CustomerID"] = pd.to_numeric(
        clean_df["CustomerID"], errors="coerce"
).astype("Int64")

    clean_df["InvoiceDate"] = pd.to_datetime(
        clean_df["InvoiceDate"], errors="coerce"
)

    cleaning_log.append({
    "Operation": "Data type standardisation",
    "Rows_Affected": len(clean_df),
    "Details": "Standardised text, numeric, customer ID and date columns."
})

    # --------------------------------------------------
    # 5. IDENTIFY MISSING VALUES
    # --------------------------------------------------

    missing_customer_ids = int(clean_df["CustomerID"].isna().sum())
    missing_descriptions = int(clean_df["Description"].isna().sum())

    cleaning_log.append({
        "Operation": "Missing value assessment",
        "Rows_Affected": missing_customer_ids + missing_descriptions,
        "Details": (
            f"Retained {missing_customer_ids:,} missing customer IDs "
            f"and {missing_descriptions:,} missing descriptions. "
            "These records may still be useful for sales analysis."
        )
    })

    # --------------------------------------------------
    # 6. FLAG CANCELLATIONS AND RETURNS
    # --------------------------------------------------

    clean_df["Is_Cancellation"] = (
        clean_df["InvoiceNo"].str.startswith("C", na=False)
    )

    clean_df["Is_Potential_Return"] = (
        (clean_df["Quantity"] < 0)
        & (~clean_df["Is_Cancellation"])
    )

    cancellation_count = int(clean_df["Is_Cancellation"].sum())
    potential_returns_count = int(clean_df["Is_Potential_Return"].sum())

    cleaning_log.append({
        "Operation": "Cancellation identification",
        "Rows_Affected": cancellation_count,
        "Details": "Flagged invoices beginning with C."
    })

    cleaning_log.append({
        "Operation": "Potential return identification",
        "Rows_Affected": potential_returns_count,
        "Details": "Flagged negative quantities outside cancellation invoices."
    })

    # --------------------------------------------------
    # 7. FLAG INVALID PRICES
    # --------------------------------------------------

    clean_df["Is_Invalid_Price"] = (
        clean_df["UnitPrice"] <= 0
    )

    invalid_price_count = int(clean_df["Is_Invalid_Price"].sum())

    cleaning_log.append({
        "Operation": "Non-positive price identification",
        "Rows_Affected": invalid_price_count,
        "Details": (
            "Flagged zero and negative unit prices. "
            "Preserved records for separate investigation."
        )
    })

    # --------------------------------------------------
    # 8. FLAG BAD-DEBT ADJUSTMENTS
    # --------------------------------------------------

    clean_df["Is_Bad_Debt_Adjustment"] = (
        clean_df["Description"]
        .str.contains("adjust bad debt", case=False, na=False)
    )

    bad_debt_count = int(
        clean_df["Is_Bad_Debt_Adjustment"].sum()
    )

    cleaning_log.append({
        "Operation": "Bad-debt adjustment identification",
        "Rows_Affected": bad_debt_count,
        "Details": "Identified bad-debt adjustment records."
    })

    # --------------------------------------------------
    # 9. CALCULATE LINE VALUE
    # --------------------------------------------------

    clean_df["LineValue"] = (
        clean_df["Quantity"] * clean_df["UnitPrice"]
    )

    cleaning_log.append({
        "Operation": "Line value calculation",
        "Rows_Affected": len(clean_df),
        "Details": "Calculated Quantity multiplied by UnitPrice."
    })

    # --------------------------------------------------
    # 10. CREATE ANALYSIS FLAGS
    # --------------------------------------------------

    clean_df["Is_Standard_Sale"] = (
        (~clean_df["Is_Cancellation"])
        & (~clean_df["Is_Potential_Return"])
        & (~clean_df["Is_Invalid_Price"])
        & (~clean_df["Is_Bad_Debt_Adjustment"])
        & (clean_df["Quantity"] > 0)
        & (clean_df["InvoiceDate"].notna())
    )

    standard_sales_count = int(clean_df["Is_Standard_Sale"].sum())

    cleaning_log.append({
        "Operation": "Standard sales identification",
        "Rows_Affected": standard_sales_count,
        "Details": (
            "Identified ordinary positive-quantity sales with "
            "valid prices and dates."
        )
    })

    # --------------------------------------------------
    # 11. CREATE CLEANING LOG DATAFRAME
    # --------------------------------------------------

    cleaning_log = pd.DataFrame(cleaning_log)

    return clean_df, cleaning_log
