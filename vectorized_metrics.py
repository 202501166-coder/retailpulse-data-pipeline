# Import the required libraries
from pathlib import Path
import numpy as np
import pandas as pd
import time

# Load the customers and transactions CSV files
customers_path = Path("data/raw/customers.csv")
transactions_path = Path("data/raw/transactions.csv")

data_customers = pd.read_csv(customers_path)
data_transaction = pd.read_csv(transactions_path)

# Function to calculate revenue using Python loops
def calculate_revenue_loop(data):

    gross_revenue = []
    net_revenue = []

    for i in range(len(data)):

        gross = data["unit_price"].iloc[i] * data["quantity"].iloc[i]

        net = gross * (1 - data["discount_pct"].iloc[i])

        gross_revenue.append(gross)
        net_revenue.append(net)

    return gross_revenue, net_revenue

# Function to calculate revenue using NumPy vectorization
def calculate_revenue_vectorized(data):

    gross_revenue = np.multiply(
        data["unit_price"].to_numpy(),
        data["quantity"].to_numpy()
    )

    net_revenue = np.multiply(
        gross_revenue,
        (1 - data["discount_pct"].to_numpy())
    )

    return gross_revenue, net_revenue

# Function to benchmark both implementations
def benchmark_revenue_calculation(data, repetitions=100):

    loop_times = []
    vectorized_times = []

    for _ in range(repetitions):

        start_time = time.perf_counter()
        calculate_revenue_loop(data)
        end_time = time.perf_counter()

        loop_times.append(end_time - start_time)

        start_time = time.perf_counter()
        calculate_revenue_vectorized(data)
        end_time = time.perf_counter()

        vectorized_times.append(end_time - start_time)

    loop_avg = np.mean(loop_times)
    vectorized_avg = np.mean(vectorized_times)

    speedup = loop_avg / vectorized_avg

    print("Benchmark Results")
    print("-------------------------")
    print(f"Loop average time:       {loop_avg:.8f} seconds")
    print(f"Vectorized average time: {vectorized_avg:.8f} seconds")
    print(f"Speedup:                 {speedup:.2f}x")

    return loop_avg, vectorized_avg

loop_time, vectorized_time = benchmark_revenue_calculation(
    data_transaction
)