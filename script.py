import os
import requests
import datetime as dt

USERNAME = os.getenv("EARTHDATA_USER")  # set env vars
PASSWORD = os.getenv("EARTHDATA_PASS")

PRODUCTS = {
    "slv": "M2T1NXSLV.5.12.4",
    "aer": "M2T1NXAER.5.12.4"
}

SAVE_DIR = "./merra2_india"
os.makedirs(SAVE_DIR, exist_ok=True)

def download(date_obj):
    version = "400"      # For 2011–present
    server = "goldsmr4"  # For 2011–present
    year = date_obj.year
    month = str(date_obj.month).zfill(2)
    day = str(date_obj.day).zfill(2)
    date_str = f"{year}{month}{day}"

    for key, product in PRODUCTS.items():
        filename = f"MERRA2_{version}.tavg1_2d_{key}_Nx.{date_str}.nc4"
        url = f"https://{server}.gesdisc.eosdis.nasa.gov/data/MERRA2/{product}/{year}/{month}/{filename}"
        local_path = os.path.join(SAVE_DIR, filename)

        print(f"⬇️ Downloading {filename} ...")
        r = requests.get(url, auth=(USERNAME, PASSWORD), stream=True)
        if r.status_code != 200:
            print(f"❌ Failed: {filename} — {r.status_code}")
        else:
            with open(local_path, "wb") as f:
                for chunk in r.iter_content(8192):
                    f.write(chunk)
            print(f"✅ Saved {local_path}")

start = dt.date(2022, 8, 24)
end   = dt.date(2022, 8, 26)
d = start
while d <= end:
    download(d)
    d += dt.timedelta(days=1)
