import requests
import pandas as pd
import json

def get_station_list():
    """
    Fetches a list of all CPCB monitoring stations for a predefined
    list of cities and saves them to a CSV file.
    """
    # The API endpoint that provides station metadata
    STATION_LIST_URL = "https://app.cpcbccr.com/caaqms/caaqms_get_stations_list_by_state_city"

    # A list of major states and cities to query.
    # You can expand this list with more state/city pairs.
    locations_to_query = [
        {"state": "Delhi", "city": "Delhi"},
        {"state": "Maharashtra", "city": "Mumbai"},
        {"state": "Maharashtra", "city": "Pune"},
        {"state": "Karnataka", "city": "Bengaluru"},
        {"state": "Telangana", "city": "Hyderabad"},
        {"state": "Tamil Nadu", "city": "Chennai"},
        {"state": "West Bengal", "city": "Kolkata"},
        {"state": "Gujarat", "city": "Ahmedabad"},
        {"state": "Punjab", "city": "Chandigarh"},
        {"state": "Andhra Pradesh", "city": "Amaravathi"},
    ]

    all_stations = []
    print("Fetching station data from CPCB portal...")

    for location in locations_to_query:
        try:
            print(f"  -> Querying {location['city']}, {location['state']}...")
            # This is a simple JSON POST request, no encryption needed here.
            response = requests.post(STATION_LIST_URL, json=location, timeout=10)
            response.raise_for_status() # Raise an exception for bad status codes

            # The response is a JSON object with a 'data' key
            stations = response.json().get('data', [])
            if stations:
                all_stations.extend(stations)

        except requests.exceptions.RequestException as e:
            print(f"    Could not fetch data for {location['city']}. Error: {e}")
        except json.JSONDecodeError:
            print(f"    Could not decode JSON for {location['city']}. Skipping.")

    if not all_stations:
        print("No station data was fetched. Exiting.")
        return

    # Convert the list of dictionaries to a pandas DataFrame for easy handling
    df = pd.DataFrame(all_stations)

    # Clean up the DataFrame by selecting and renaming important columns
    df = df[['station_id', 'station_name', 'state', 'city']]
    df.rename(columns={'station_id': 'Site ID', 'station_name': 'Station Name', 'state': 'State', 'city': 'City'}, inplace=True)
    
    # Save the data to a CSV file
    output_filename = "all_cpcb_stations.csv"
    df.to_csv(output_filename, index=False)

    print(f"\n✅ Success! All station information saved to '{output_filename}'")

if __name__ == "__main__":
    get_station_list()