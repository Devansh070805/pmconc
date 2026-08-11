# -*- coding: utf-8 -*-
"""
pmconc.py

This script explores MERRA-2 and INSAT-3D data, then regrids INSAT AOD onto MERRA-2 grid.
Requires: Python 3.10 + Conda environment with xarray, xesmf, esmpy, netCDF4, h5netcdf.
"""

import os
import numpy as np
import pandas as pd
import xarray as xr
from netCDF4 import Dataset
import h5py
import xesmf as xe

# ===============================
# Paths (change to your local paths)
# ===============================
merra_path = "/path/to/nasa_data/MERRA2_400.tavg1_2d_slv_Nx.20220824.SUB.nc"
insat_path = "/path/to/MOSDAC_Downloads/Aug25_141755/3DIMG_01APR2023_0530_L2G_AOD_V02R00.h5"

# ===============================
# Explore MERRA-2 Dataset
# ===============================
data = Dataset(merra_path, mode="r")

print("MERRA-2 Dimensions:", list(data.dimensions.keys()))
print("MERRA-2 Variables:", list(data.variables.keys()))
print("MERRA-2 Global Attributes:", list(data.ncattrs()))
print(data)  # summary of the data
print(data['time'])
print(data['T2M'])

# Open with xarray for easier manipulation
ds = xr.open_dataset(merra_path)
df = ds['T2M'].to_dataframe().reset_index()
print(df.head())

# ===============================
# Explore INSAT-3D Dataset
# ===============================
with h5py.File(insat_path, "r") as file:
    print("INSAT Keys: ", list(file.keys()))
    dataset_name = list(file.keys())[0]
    data = file[dataset_name][:]
    print("Shape:", data.shape)
    print("Data sample:", data)

# Open INSAT as xarray
insat = xr.open_dataset(insat_path, engine='h5netcdf')
insat = insat.rename({'latitude': 'lat', 'longitude': 'lon'})
print(insat)

# ===============================
# Regridding INSAT onto MERRA-2 grid
# ===============================
# Use MERRA-2 as master (coarse) grid
regridder = xe.Regridder(insat, ds, method='conservative')

# Apply regridding to AOD variable
insat_on_merra = regridder(insat['AOD'])

# Save regridded data
insat_on_merra.to_netcdf('INSAT_on_MERRA.nc')
print("Regridding complete! Saved as INSAT_on_MERRA.nc")
