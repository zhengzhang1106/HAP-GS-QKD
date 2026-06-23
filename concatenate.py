import os
import pandas as pd

# Define the directory where the files are stored
directory = "./1min/18gs1hr1min4sat"
output_path = "./18gs24hr10min"

# List of ground stations
GS = ["London","Frankfurt", "Graz", "Johanessburg", "Sao Paulo", "Tokyo", "Auckland", "New Delhi", "Mumbai","Bangalore", "Xinglong",  "Melborne", "Perth","Brisbane", "Albany","Nashville","Denver","Nanshan"]

# Group files by city and RAAN
file_groups = {}
for raan in [80, 90, 110, 130]:
    for s in range(1, 5):
        for gs in GS:
            for t in range(24):
                group_files = []
                for m in range(60):
                    curr_file = f"{directory}/{t + 1}hr/{raan}/{s}/{m + 1}min/t{m}global_satelliteElevAngle_{gs}_{raan}.csv"
                    if os.path.exists(curr_file):
                        group_files.append(curr_file)
                    else:
                        print(F"NO FILE FOR RAAN = {raan} for GS {gs} in file path: {curr_file}")
            
                if group_files:
                    # print("YAY")
                    # print(sorted(group_files))
                    df_list = [pd.read_csv(file) for file in sorted(group_files)]
                    concatenated_df = pd.concat(df_list, ignore_index=True)
                    
                    os.makedirs(os.path.join(output_path, f"{raan}"), exist_ok=True)
                    output_file = os.path.join(output_path , f"{raan}", f"t{t}global{s}_satelliteElevAngle_{gs}_{raan}.csv")
                    
                    concatenated_df = concatenated_df.sort_values(by=concatenated_df.columns[0])
                    concatenated_df.to_csv(output_file, index=False)
                    print(f"Concatenated CSV saved as: {output_file}")
                    # file_groups[(gs, f"{raan}_{s}")] = group_files

# Process each group separately
# for (gs, raan), group_files in file_groups.items():
#     print(sorted(group_files))
    # df_list = [pd.read_csv(file) for file in sorted(group_files)]
    # concatenated_df = pd.concat(df_list, ignore_index=True)

    # first_col = concatenated_df.columns[0]
    # concatenated_df = concatenated_df.sort_values(by=first_col).reset_index(drop=True)
    
    # # Save per city and RAAN
    # output_file = os.path.join(output_path , f"global0_satelliteElevAngle_{gs}_{raan}.csv")
    # concatenated_df.to_csv(output_file, index=False)
    # print(f"Concatenated CSV saved as: {output_file}")