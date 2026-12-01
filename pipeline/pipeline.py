import sys

import pandas as pd

print("arguments", sys.argv)

day = int(sys.argv[1])

print(f"Running pipeline for day {day}")


df = pd.DataFrame({"month": [1, 2], "num_passengers": [3, 4]})
df["day"] = day
print(df.head())

df.to_parquet(f"output_day_{sys.argv[1]}.parquet")