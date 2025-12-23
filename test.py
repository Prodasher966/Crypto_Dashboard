import pandas as pd

# Load the CSV file
df = pd.read_csv('data/crypto_historical_365days.csv')

# Get the column names and their data types
column_types = df.dtypes

# Print the column names and their types
print(column_types)
