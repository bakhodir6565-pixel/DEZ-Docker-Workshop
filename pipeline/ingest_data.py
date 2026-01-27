#!/usr/bin/env python
# coding: utf-8

import pandas as pd
from sqlalchemy import create_engine
from tqdm.auto import tqdm
import click

dtype = {
    "VendorID": "Int64",
    "passenger_count": "Int64",
    "trip_distance": "float64",
    "RatecodeID": "Int64",
    "store_and_fwd_flag": "string",
    "PULocationID": "Int64",
    "DOLocationID": "Int64",
    "payment_type": "Int64",
    "fare_amount": "float64",
    "extra": "float64",
    "mta_tax": "float64",
    "tip_amount": "float64",
    "tolls_amount": "float64",
    "improvement_surcharge": "float64",
    "total_amount": "float64",
    "congestion_surcharge": "float64"
}

parse_dates = [
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime"
]


# df = pd.read_csv(
#     url,
#     dtype=dtype,
#     parse_dates=parse_dates
# )

# df.head()

# # Get DDL Schema
# print(pd.io.sql.get_schema(df, name='yellow_taxi_data', con=engine))


# # Create the Table
# # head(n=0) makes sure we only create the table, we don't add any data yet.

# df.head(n=0).to_sql(name='yellow_taxi_data', con=engine, if_exists='replace')


@click.command()
@click.option('--year', type=int, default=2021, help='Year for the taxi data')
@click.option('--month', type=int, default=1, help='Month for the taxi data')
@click.option('--pg-user', type=str, default='root', help='PostgreSQL user')
@click.option('--pg-password', type=str, default='root', help='PostgreSQL password')
@click.option('--pg-host', type=str, default='localhost', help='PostgreSQL host')
@click.option('--pg-port', type=int, default=5432, help='PostgreSQL port')
@click.option('--pg-db', type=str, default='ny_taxi', help='PostgreSQL database name')
@click.option('--chunk-size', type=int, default=100000, help='Chunk size for reading CSV')
@click.option('--target-table', type=str, default='yellow_taxi_data', help='Target table name')
def run(year, month, pg_user, pg_password, pg_host, pg_port, pg_db, chunk_size, target_table):
    prefix = 'https://github.com/DataTalksClub/nyc-tlc-data/releases/download/yellow'
    url = f'{prefix}/yellow_tripdata_{year}-{month:02d}.csv.gz'

    engine = create_engine(f'postgresql://{pg_user}:{pg_password}@{pg_host}:{pg_port}/{pg_db}')

    df_iter = pd.read_csv(
        url,
        dtype=dtype,
        parse_dates=parse_dates,
        iterator=True,
        chunksize=chunk_size
    )

    first = True
    for df_chunk in tqdm(df_iter):
        if first:
            df_chunk.head(n=0).to_sql(
                name=target_table, 
                con=engine, 
                if_exists='replace'
            )
            first = False
        
        df_chunk.to_sql(
            name=target_table, 
            con=engine, 
            if_exists='append'
        )

if __name__ == '__main__':
    run()







