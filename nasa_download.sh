#!/bin/bash

URL_FILE="subset_M2T1NXSLV_5.12.4_20250813_064012_.txt"
DOWNLOAD_DIR="./downloads"
mkdir -p "$DOWNLOAD_DIR"

while IFS= read -r url; do
    [[ -z "$url" ]] && continue
    wget --load-cookies ~/.urs_cookies --save-cookies ~/.urs_cookies --keep-session-cookies \
         --no-check-certificate -P "$DOWNLOAD_DIR" "$url"
done < "$URL_FILE"
