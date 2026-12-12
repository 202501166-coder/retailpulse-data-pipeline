# Import the required libraries
from pathlib import Path
import pandas as pd

# Load the customers and transactions CSV files
customers_path = Path("data/raw/customers.csv")
transactions_path = Path("data/raw/transactions.csv")

data_customers = pd.read_csv(customers_path)
data_transaction = pd.read_csv(transactions_path)


# Function to convert date columns into datetime format
def convert_date_columns(data):

    if "signup_date" in data.columns:
        data["signup_date"] = pd.to_datetime(
            data["signup_date"], format="mixed", dayfirst=True
        )

    if "order_date" in data.columns:
        data["order_date"] = pd.to_datetime(
            data["order_date"], format="mixed", dayfirst=True
        )

    return data


# Function to remove unnecessary spaces from a string
def remove_extra_spaces(s: str) -> str:
    return " ".join(s.split())


# Function to remove unnecessary spaces from all string columns
def clean_string_columns(data):

    for col in data.columns:
        for i in data.index:

            if isinstance(data.at[i, col], str):
                data.at[i, col] = remove_extra_spaces(data.at[i, col])

    return data


# Function to standardize text casing in selected text columns
def standardize_text_casing(data):

    # List of columns where title casing is appropriate
    text_columns = [
        "customer_name",
        "region",
        "loyalty_tier",
        "product_category",
        "payment_status"
    ]

    for col in text_columns:

        if col in data.columns:
            for i in data.index:

                if isinstance(data.at[i, col], str):
                    data.at[i, col] = data.at[i, col].title()

    return data


# Function to remove duplicate customer records based on customer_id
def remove_customer_duplicates(data):

    if "customer_id" in data.columns:
        data = data.drop_duplicates(
            subset=["customer_id"],
            keep="first"
        )

    return data


# Function to remove duplicate transaction records based on transaction_id
def remove_transaction_duplicates(data):

    if "transaction_id" in data.columns:
        data = data.drop_duplicates(
            subset=["transaction_id"],
            keep="first"
        )

    return data


# Function to replace missing discount values with 0.0
def fill_missing_discount_values(data):

    if "discount_pct" in data.columns:
        data = data.fillna({"discount_pct": 0.0})

    return data


# Function to replace missing unit prices with the median value
def fill_missing_unitprice_values(data):

    if "unit_price" in data.columns:

        median_value = data["unit_price"].median()

        if pd.notna(median_value):
            data = data.fillna({"unit_price": median_value})

    return data


# Function to replace missing customer regions with Unknown
def fill_missing_region_values(data):

    if "region" in data.columns:
        data["region"] = data["region"].fillna("Unknown")

    return data


# Function to perform common cleaning operations
def clean_common_data(data):

    data = clean_string_columns(data)
    data = convert_date_columns(data)
    data = standardize_text_casing(data)

    return data


# Function to clean the customers dataset
def clean_customers_data(data):

    data = clean_common_data(data)
    data = remove_customer_duplicates(data)
    data = fill_missing_region_values(data)

    return data


# Function to clean the transactions dataset
def clean_transactions_data(data):

    data = clean_common_data(data)
    data = remove_transaction_duplicates(data)
    data = fill_missing_discount_values(data)
    data = fill_missing_unitprice_values(data)

    return data


# Display the dataset shapes before cleaning
print("Before data cleaning:")

print("Customers dataset shape:", data_customers.shape)
print("Transactions dataset shape:", data_transaction.shape)


# Apply the cleaning functions to both datasets
data_customers = clean_customers_data(data_customers)
data_transaction = clean_transactions_data(data_transaction)


# Display the dataset shapes after cleaning
print("\nAfter data cleaning:")

print("Customers dataset shape:", data_customers.shape)
print("Transactions dataset shape:", data_transaction.shape)


# Display the first five rows of the cleaned datasets
print("\nCleaned customers data:")
print(data_customers.head())

print("\nCleaned transactions data:")
print(data_transaction.head())


# Display the number of missing values in each dataset
print("\nMissing values in customers dataset:")
print(data_customers.isnull().sum())

print("\nMissing values in transactions dataset:")
print(data_transaction.isnull().sum())
