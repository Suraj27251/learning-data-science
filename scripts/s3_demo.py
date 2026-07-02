import boto3
import pandas as pd
from io import BytesIO

# Create S3 client
s3 = boto3.client("s3")

bucket = "suraj-learning-data-pipeline-2026"

key = "learning data science/raw/olist_orders_dataset.csv"

print("Downloading file from S3...")

response = s3.get_object(
    Bucket=bucket,
    Key=key
)

print("Loading into Pandas...")

df = pd.read_csv(BytesIO(response["Body"].read()))

print("\nFirst 5 rows:\n")
print(df.head())

print("\nDataset Information")
print("-------------------")
print("Rows    :", len(df))
print("Columns :", len(df.columns))

print("\nColumn Names:")
print(df.columns.tolist())