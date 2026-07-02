import boto3
import pandas as pd
from io import BytesIO

BUCKET = "suraj-learning-data-pipeline-2026"

def extract_orders():
    s3 = boto3.client("s3")

    key = "learning data science/raw/olist_orders_dataset.csv"

    response = s3.get_object(
        Bucket=BUCKET,
        Key=key
    )

    df = pd.read_csv(BytesIO(response["Body"].read()))

    print(f"Extracted {len(df)} rows")

    return df