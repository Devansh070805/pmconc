#!/bin/bash
# Combined MERRA-2 downloader: Meteorology + Aerosols (hourly, per day)

START_DATE="2022-08-24"
END_DATE="2024-06-18"

# India bounding box (with buffer)
lat_min=6.0
lat_max=37.5
lon_min=68.0
lon_max=97.5

current_date="$START_DATE"

while [ "$(date -d "$current_date" +%Y-%m-%d)" != "$(date -d "$END_DATE + 1 day" +%Y-%m-%d)" ]; do
    year=$(date -d "$current_date" +%Y)
    month=$(date -d "$current_date" +%m)
    day=$(date -d "$current_date" +%d)
    doy=$(date -d "$current_date" +%j)

    echo "Downloading data for $current_date..."

    # 1) Meteorology: M2T1NXSLV
    slv_file="MERRA2_400.tavg1_2d_slv_Nx.${year}${month}${day}.nc4"
    slv_url="https://goldsmr4.gesdisc.eosdis.nasa.gov/opendap/MERRA2/M2T1NXSLV.5.12.4/${year}/${doy}/${slv_file}?T2M[0:23][${lat_min}:${lat_max}][${lon_min}:${lon_max}],U10M[0:23][${lat_min}:${lat_max}][${lon_min}:${lon_max}],V10M[0:23][${lat_min}:${lat_max}][${lon_min}:${lon_max}],QV2M[0:23][${lat_min}:${lat_max}][${lon_min}:${lon_max}],PS[0:23][${lat_min}:${lat_max}][${lon_min}:${lon_max}]"

    wget --load-cookies ~/.urs_cookies --save-cookies ~/.urs_cookies --keep-session-cookies "${slv_url}" -O "${slv_file}"

    # 2) Aerosols: M2T1NXAER
    aer_file="MERRA2_400.tavg1_2d_aer_Nx.${year}${month}${day}.nc4"
    aer_url="https://goldsmr4.gesdisc.eosdis.nasa.gov/opendap/MERRA2/M2T1NXAER.5.12.4/${year}/${doy}/${aer_file}?TOTEXTTAU[0:23][${lat_min}:${lat_max}][${lon_min}:${lon_max}],BCEXTTAU[0:23][${lat_min}:${lat_max}][${lon_min}:${lon_max}],DUEXTTAU[0:23][${lat_min}:${lat_max}][${lon_min}:${lon_max}],SUEXTTAU[0:23][${lat_min}:${lat_max}][${lon_min}:${lon_max}],OCEXTTAU[0:23][${lat_min}:${lat_max}][${lon_min}:${lon_max}],SSEXTTAU[0:23][${lat_min}:${lat_max}][${lon_min}:${lon_max}]"

    wget --load-cookies ~/.urs_cookies --save-cookies ~/.urs_cookies --keep-session-cookies "${aer_url}" -O "${aer_file}"

    current_date=$(date -d "$current_date + 1 day" +%Y-%m-%d)
done
