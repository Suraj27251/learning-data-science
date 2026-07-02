import boto3
import pandas as pd
from io import BytesIO

# Connect to S3
s3 = boto3.client("s3")

bucket = "suraj-learning-data-pipeline-2026"
key = "learning data science/raw/olist_orders_dataset.csv"

# Read CSV from S3
response = s3.get_object(Bucket=bucket, Key=key)
df = pd.read_csv(BytesIO(response["Body"].read()))

print("=" * 60)
print("DATASET SHAPE")
print("=" * 60)
print(df.shape)

print("\n" + "=" * 60)
print("COLUMN TYPES")
print("=" * 60)
print(df.dtypes)

print("\n" + "=" * 60)
print("MISSING VALUES")
print("=" * 60)
print(df.isnull().sum())

print("\n" + "=" * 60)
print("ORDER STATUS")
print("=" * 60)
print(df["order_status"].value_counts())

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print(df.describe(include="all"))