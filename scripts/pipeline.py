from extract import extract_orders
from transform import transform_orders
from load import load_orders


def main():

    print("=" * 50)
    print("Starting ETL Pipeline")
    print("=" * 50)

    df = extract_orders()

    df = transform_orders(df)

    load_orders(df)

    print("=" * 50)
    print("Pipeline Completed Successfully")
    print("=" * 50)


if __name__ == "__main__":
    main()