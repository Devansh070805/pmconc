import re
import pandas as pd

with open("stat.txt", "r") as f:
    content = f.read()

pattern = re.compile(
    r"'station_name'\s*:\s*'([^']+)'.*?'latitude'\s*:\s*'([^']+)'\s*,\s*'longitude'\s*:\s*'([^']+)'",
    re.DOTALL
)

matches = pattern.findall(content)

df_coords = pd.DataFrame(matches, columns=["Station Name", "Latitude", "Longitude"])
df_coords.to_csv("stations_coordinates.csv", index=False)

print(df_coords.head())
print((len)(df_coords))
