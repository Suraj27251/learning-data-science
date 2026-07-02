import boto3
from io import StringIO

BUCKET = "suraj-learning-data-pipeline-2026"


def load_orders(df):

    csv_buffer = StringIO()

    df.to_csv(csv_buffer, index=False)

    s3 = boto3.client("s3")

    s3.put_object(
        Bucket=BUCKET,
        Key="learning data science/processed/orders_clean.csv",
        Body=csv_buffer.getvalue()
    )

    print("Uploaded processed dataset to S3")