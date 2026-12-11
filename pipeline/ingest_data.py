import argparse
import os
import urllib.request

import pyarrow.parquet as pq
from sqlalchemy import create_engine

URL = "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2025-01.parquet"


def main():
    p = argparse.ArgumentParser(description="Load NYC yellow taxi parquet into Postgres")
    p.add_argument("--user", default="root")
    p.add_argument("--password", default="root")
    p.add_argument("--host", default="localhost")
    p.add_argument("--port", default="5432")
    p.add_argument("--db", default="ny_taxi")
    p.add_argument("--table", default="yellow_taxi_data")
    p.add_argument("--url", default=URL)
    p.add_argument("--batch-size", type=int, default=100_000)
    args = p.parse_args()

    path = "/tmp/yellow_tripdata.parquet"
    if not os.path.exists(path):
        print(f"Downloading {args.url}")
        urllib.request.urlretrieve(args.url, path)

    engine = create_engine(
        f"postgresql+psycopg2://{args.user}:{args.password}@{args.host}:{args.port}/{args.db}"
    )

    pf = pq.ParquetFile(path)
    total = 0
    for i, batch in enumerate(pf.iter_batches(batch_size=args.batch_size)):
        df = batch.to_pandas()
        df.to_sql(
            args.table,
            engine,
            if_exists="replace" if i == 0 else "append",
            index=False,
        )
        total += len(df)
        print(f"Batch {i}: loaded {total} rows so far")

    print("Done")


if __name__ == "__main__":
    main()
