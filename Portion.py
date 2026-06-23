import pandas as pd
import numpy as np
import os
import sys

nine_gs = ["Graz", "Johanessburg", "Sao Paulo", "Tokyo", "Auckland", "Mumbai","Xinglong", "Melborne", "Denver"]
ten_gs =  ["Frankfurt", "Graz", "Johanessburg", "Sao Paulo", "Tokyo", "Auckland", "Mumbai","Xinglong", "Melborne", "Denver"]
eleven_gs  = ["London","Frankfurt", "Graz", "Johanessburg", "Sao Paulo", "Tokyo", "Auckland", "Mumbai","Xinglong", "Melborne", "Denver"]
twelve_gs = ["London","Frankfurt", "Graz", "Johanessburg", "Sao Paulo", "Tokyo", "Auckland", "New Delhi", "Mumbai","Xinglong", "Melborne", "Denver"]
thirteen_gs = ["London", "Frankfurt", "Graz", "Johanessburg", "Sao Paulo", "Tokyo", "Auckland", 
                "New Delhi", "Mumbai", "Bangalore", "Xinglong", "Melborne", "Denver"]
gs18 = ["London","Frankfurt", "Graz", "Johanessburg", "Sao Paulo", "Tokyo", "Auckland", "New Delhi", 
        "Mumbai","Bangalore", "Xinglong",  "Melborne", "Perth","Brisbane", "Albany","Nashville","Denver","Nanshan"]

gs_list = {9: nine_gs, 10: ten_gs, 11:eleven_gs, 12:twelve_gs, 13:thirteen_gs, 18:gs18}

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

# def distribute_key_by_visibility(total_capacity, visibility_counts):
#     total_vis = sum(visibility_counts)
#     if total_vis == 0:
#         return [0.0] * len(visibility_counts)
#     portions = [v / total_vis for v in visibility_counts]
#     return [p * total_capacity for p in portions]

def distribute_key_by_visibility(total_capacity, visibility_counts):
    n = len(visibility_counts)
    result = [0.0] * n
    total_vis = sum(visibility_counts)

    if total_vis == 0:
        return result

    # Proportional distribution
    portions = [v / total_vis for v in visibility_counts]
    result = [p * total_capacity for p in portions]
    return result


def process_hour(hour, orbit_base, key_base, city, raan, sat, output_base):
    orbit_file = f"{orbit_base}/{hour + 1}hr/{raan}/t0global{sat}_satelliteElevAngle_{city}_{raan}.csv"
    key_file = os.path.join(key_base, f"{hour + 1}hr", f"Data_Centres_Global_Satellite_t0.csv")

    # print(orbit_file)
    # print(key_file)

    if not os.path.exists(orbit_file):
        print(f"Missing file(s) for -ORBIT- hour {hour}, city {city}, RAAN {raan}, sat {sat}")
        return

    if not os.path.exists(key_file):
        print(f"Missing file(s) for -KEY- hour {hour} ==== {key_file}")
        return

    df_orbit = pd.read_csv(orbit_file)
    df_key = pd.read_csv(key_file)

    time_col = "currentTime"
    elevation_col = "elevationAngle"

    n_slices = 6
    slice_duration = 3600 // n_slices
    records = [[] for _ in range(n_slices)]

    sat_path = f"{raan}_{sat}"
    orbit_is_empty = df_orbit.empty or df_orbit.shape[0] == 0

    for _, row in df_key.iterrows():
        if row['satellite_path'] != sat_path or row['ground_core_station'] != city:
            continue

        gs = row['ground_core_station']
        total_capacity = row['capacity']

        visibility = [0] * n_slices

        if not orbit_is_empty:
            for _, orow in df_orbit.iterrows():
                t = int(orow[time_col])
                elev = orow[elevation_col]
                if elev > 0:
                    slot = (t % 3600) // slice_duration
                    visibility[slot] += 1

        capacities = distribute_key_by_visibility(total_capacity, visibility)
        capacities = [int(round(c)) for c in capacities]

        for i in range(n_slices):
            records[i].append({
                "ground_core_station": gs,
                "satellite_path": sat_path,
                "capacity": capacities[i]
            })

    # Save each 5-minute slot file
    ensure_dir(output_base)

    for i in range(n_slices):
        df_out = pd.DataFrame(records[i])
        output_path = os.path.join(output_base, f"Data_Centres_Global_Satellite_t{i}.csv")

        # Always ensure the file has a header, even if first write is empty
        if os.path.exists(output_path):
            df_out.to_csv(output_path, mode='a', header=False, index=False)
        else:
            if df_out.empty:
                pd.DataFrame(columns=["ground_core_station", "satellite_path", "capacity"]).to_csv(output_path, index=False)
            else:
                df_out.to_csv(output_path, index=False)


def main():
    total_gs = int(sys.argv[1])
    # === Example usage ===
    orbit_base = f"./SatelliteData/60min/18gs24hr1hr60min10deg"

    # Create All Paths for the output
    for cc in list(range(0, 100, 5)):
        for t in range(0, 24): # Outer Step
            os.makedirs(os.path.join(f"./Result/10min_portion/{total_gs}gs24hr1hr10min10deg/", f"cc{cc}", f"{t + 1}hr"), exist_ok=True)

    for cc in list(range(0, 100, 5)):
        key_base = f"./Result/60min/18gs24hr1hr60min10deg/cc{cc}"
        for t in range(0,24):
            for city in gs_list[total_gs]:
                result_base = os.path.join(f"./Result/10min_portion/{total_gs}gs24hr1hr10min10deg/", f"cc{cc}", f"{t + 1}hr")
                print(f"RESULT SAVED TO FOLDER PATH: {result_base}")
                for raan in [80, 90, 110, 130]:
                    for s in range(1, 5):
                            process_hour(t, orbit_base, key_base, city, raan, s, result_base)
            
if __name__ == "__main__":
    main()