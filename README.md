# Fruityvice-API-Implementation

# Fruityvice API to Pandas DataFrame

A Python lab script that queries the Fruityvice REST API using `requests`, parses the nested JSON payload into a flattened `pandas` DataFrame, and demonstrates label/boolean filtering (`loc`) and positional indexing (`iloc`).

## Project Structure

text
fruityvice-api-pandas-analysis/
├── README.md
└── fruityvice_api.py

## Prerequisites & Installation

Python: 3.14
pip install pandas
pip install requests

## How to Run

python fruityvice_api.py

## What the Script Does

1.Fetches fruit nutrition data from the Fruityvice endpoint (https://fruityvice.com/api/fruit/all) using requests.get().

2.Parses the JSON text with json.loads(data.text) (or data.json()).

3.Flattens the nested nutritions dictionary into columns using pd.json_normalize().

4.Filters rows using a boolean mask (df2["name"] == "Cherry") with df2.loc[...] and extracts family and genus values via cherry.iloc[0].

## Notes

df2["name"] == "Cherry" returns a boolean mask (True/False Series), not a row number.

df2.loc[...] keeps original index labels, so cherry.iloc[0] selects the first matching row by position 0.
