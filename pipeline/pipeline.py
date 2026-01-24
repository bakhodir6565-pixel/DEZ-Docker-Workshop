import sys
import pandas as pd

month = int(sys.argv[1])

print(f"Pipeline module loaded, month = {month}", file=sys.stderr)

df = pd.DataFrame({"day": [1, 2, 3], "num_of_passangers": [12, 15, 16]})

df['month'] = month

print(df.head())

df.to_parquet(f"pipeline_output_month={month}.parquet")

# pd.DataFrame({"month": [month]}).to_csv("/tmp/pipeline_output.csv", index=False)

