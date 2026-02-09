import requests
import pandas as pd

# 1. Define Coordinates
locations = {
    "Mersin": {"lat": 36.65, "lon": 34.50},
    "Krakow": {"lat": 50.06, "lon": 19.92}
}

print("Step 1 Complete: Coordinates entered.")

# 2. Setup NASA API Function
def get_nasa_data(latitude, longitude):
    base_url = "https://power.larc.nasa.gov/api/temporal/daily/point"
    params = {
        "parameters": "ALLSKY_SFC_SW_DWN,T2M",
        "community": "RE",
        "longitude": longitude,
        "latitude": latitude,
        "start": "20240101",
        "end": "20241231",
        "format": "JSON"
    }
    response = requests.get(base_url, params=params)
    return response.json()

print("Step 2 Complete: API function is ready.")

# 3. Fetch Mersin Data
print("Fetching data from NASA... Please wait.")
mersin_raw = get_nasa_data(locations["Mersin"]["lat"], locations["Mersin"]["lon"])

# 4. Preview Data

jan_first_value = mersin_raw['properties']['parameter']['ALLSKY_SFC_SW_DWN']['20240101']
print(f"Success! Mersin Radiation on 2024-01-01: {jan_first_value} kWh/m^2/day")
# 5. Fetching Full Datasets
print("\nFetching full 2024 datasets for both cities...")

mersin_data = get_nasa_data(locations["Mersin"]["lat"], locations["Mersin"]["lon"])
krakow_data = get_nasa_data(locations["Krakow"]["lat"], locations["Krakow"]["lon"])

# Extracting only the radiation (ALLSKY_SFC_SW_DWN) parameters
mersin_rad = mersin_data['properties']['parameter']['ALLSKY_SFC_SW_DWN']
krakow_rad = krakow_data['properties']['parameter']['ALLSKY_SFC_SW_DWN']

# 6. Creating a Comparison Table (DataFrame)
df = pd.DataFrame({
    "Mersin_Radiation": mersin_rad,
    "Krakow_Radiation": krakow_rad
})


df.index = pd.to_datetime(df.index)

print("Step 6 Complete: Data successfully organized into a table.")
print("\nFirst 5 days of comparison:")
print(df.head())
# 7. Monthly Analysis

monthly_df = df.resample('ME').mean()

print("\nStep 7 Complete: Monthly averages calculated.")
print(monthly_df)


annual_total = df.sum()
print("\nAnnual Total Radiation (kWh/m^2/year):")
print(annual_total)
import matplotlib.pyplot as plt

# 8. Visualization
plt.figure(figsize=(12, 6))

# Plotting Mersin
plt.plot(monthly_df.index, monthly_df['Mersin_Radiation'], 
         label='Mersin (Turkey)', color='orange', marker='o', linewidth=2)

# Plotting Krakow
plt.plot(monthly_df.index, monthly_df['Krakow_Radiation'], 
         label='Krakow (Poland)', color='blue', marker='o', linewidth=2)


plt.title('Monthly Solar Radiation Comparison: Mersin vs Krakow (2024)', fontsize=14)
plt.xlabel('Month', fontsize=12)
plt.ylabel('Solar Radiation (kWh/m^2/day)', fontsize=12)
plt.legend()
plt.grid(True, linestyle='--', alpha=0.7)


plt.savefig('solar_comparison_plot.png')
print("\nStep 8 Complete: Plot has been generated and saved as 'solar_comparison_plot.png'.")


plt.show()
