#Fruityvice API
'''Another, more common way to use APIs, is through requests library. The next lab, Requests and HTTP, will contain more information about requests.

We will start by importing all required libraries.'''

import requests
import json
import pandas as pd

#We will obtain the fruityvice API data using the requests.get("url") function. To keep this lab reproducible, we request an archived snapshot of the API response. The data is in a json format.

data = requests.get("https://web.archive.org/web/20240929211114/https://fruityvice.com/api/fruit/all", timeout=30)
data.raise_for_status()
#We will retrieve results using json.loads() function.

results =json.loads(data.text)
# print(results)
# print(type(results))
results_df=pd.DataFrame(results)
print(results_df.to_string())
'''The result is in a nested json format. The 'nutrition' column contains multiple subcolumns, so the data needs to be 'flattened' or normalized.'''
results_df2=pd.json_normalize(results)
print(results_df2.to_string())

#Let's see if we can extract some information from this dataframe. Perhaps, we need to know the family and genus of a cherry.
cherry =results_df2.loc[results_df2["name"] == "Cherry"]
print((cherry.iloc[0]['family']),(cherry.iloc[0]['genus']))
# In this Exercise, find out how many calories are contained in a banana.
banana =results_df2.loc[results_df2["name"] == "Banana"]
print(banana.iloc[0]["nutritions.calories"])


