import numpy as np
import pandas as pd

data = pd.read_csv("stations_coordinates.csv")
print(data.head())
print(data.columns)
change = []
for station in data["Station Name"]:
    tt = station.replace(",","").replace(" -","")
    change.append(tt)

print(change)
print((len(change)))

fixed = data.copy()
fixed.drop(columns=["Station Name"])
fixed["Station Name"] = change

fixed.to_csv("mod_stations.csv", index = False)