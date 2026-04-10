import requests
import pandas as pd
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("weather_etl")

url = "https://api.open-meteo.com/v1/forecast"


CITIES = [
    {"name": "Bogotá", "latitude": 4.711, "longitude": -74.072},
    {"name": "Mexico City", "latitude": 19.4326, "longitude": -99.1332},
    {"name": "Lima", "latitude": -12.0464, "longitude": -77.0428},
    {"name": "Sao Paulo", "latitude": -23.5505, "longitude": -46.6333},
    {"name": "Punta Cana", "latitude": 18.582, "longitude": -68.405},
]


def extract(city: dict) -> dict:  # Extract weather data for a given city
    try:
        params = {
            "latitude": city["latitude"],
            "longitude": city["longitude"],
            # Request daily max and min temperatures
            "daily": ["temperature_2m_max", "temperature_2m_min"],
            "timezone": "auto",
            "forecast_days": 7
        }
        # Make the API request with the specified parameters
        response = requests.get(url, params=params)
        response.raise_for_status()  # Check if the request was successful
        data = response.json()  # Parse the JSON response into a Python dictionary
        return data
    except requests.exceptions.RequestException as e:
        logger.error(f"Request failed for {city['name']}: {e}")
        return None


# Transform the raw data into a structured DataFrame with additional features
def transform(data: pd.DataFrame) -> pd.DataFrame:
    try:
        # Extract the daily weather data from the API response
        daily = data["daily"]
        df = pd.DataFrame(daily)
        df["city"] = city["name"]
        df = df.rename(columns={"time": "date",
                                "temperature_2m_max": "max_temp",
                                "temperature_2m_min": "min_temp"})
        # Convert date column to datetime format
        df["date"] = pd.to_datetime(df["date"])
        # Create a new column for temperature range
        df["temp_range"] = df["max_temp"] - df["min_temp"]
        df["feels_hot"] = df["max_temp"] > 25
        # Reorder columns to have city first, then date, max_temp, min_temp, and temp_range
        df = df[["city", "date", "max_temp",
                 "min_temp", "temp_range", "feels_hot"]]
        return df
    except KeyError as e:
        logger.error(f"Key error during transformation: {e}")
        return None


def load(df: pd.DataFrame, Path: str) -> None:
    try:
        # Save the final DataFrame to a CSV file without the index
        df.to_csv(Path, index=False)
        print(f"Saved {len(df)} rows to {Path}")
        print(df)
    except Exception as e:
        logger.error(f"Error during loading: {e}")


if __name__ == "__main__":  # Main ETL process: extract, transform, and load weather data for multiple cities
    all_dfs = []
    for city in CITIES:  # Iterate through the list of cities and perform the ETL process for each city
        raw = extract(city)
        if raw:
            clean = transform(raw)
            if clean is not None:
                all_dfs.append(clean)

    if all_dfs:

        final_df = pd.concat(all_dfs, ignore_index=True)
        load(final_df, "weather_data.csv")
    else:
        logger.warning("No data to load.")
