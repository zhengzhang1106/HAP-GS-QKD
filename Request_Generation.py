# -*- coding: utf-8 -*-
"""
Created on Mon May 10 17:20:58 2021

@author: Duncan McArthur
"""

from os.path import join

import numpy as np
import pandas as pd
import csv
import os
import sys
from input.read_input import get_input
from input.write_input import (print_header, print_input)
from channel.atmosphere.atmos_data import get_f_atm
from optimize.optimiser import (set_constraints, opt_arrays, out_heads)
from key.get_key import (SKL_main_loop, SKL_main_loop_2)
from output.outputs import (out_arrays, get_timings, format_time)
from generate_graphs_for_satellite_problem import Network_Structure
from satellite_utils import (get_Tij, get_satellite_ground_stations, get_ground_core_stations)
from store_satellite_data_simple_graph import Store_Network_Problem

###############################################################################
site_height = {"London": 11, "Madrid": 66, "Edinburgh": 47, "Athens": 20, "Barcelona": 12, "Paris": 35, "Nantes": 20,
               "Lyon": 237, "Lisbon": 2, "Bern": 540, "Freiburg": 280, "Milan": 120, "Florence": 50, "Naples": 100,
               "Frankfurt": 110, "Dortmund":86 , "Berlin": 35, "Ioannina": 480}

site_height = {"London": 11, "Frankfurt": 112, "Graz": 490, "Johanessburg": 1753, "Sao Paulo": 760, "Tokyo": 40,
                    "Auckland": 200,
                    "New Dehli": 216, "Mumbai": 14, "Bangalore": 920,
                    "Xinglong": 890, "Nanshan": 2028, "Perth": 0, "Brisbane": 32, "Melborne": 31, "Albany": 45,
                    "Denver": 1609}
###############################################################################

# Set the inpufile path and filename(s);
# Path to input files, empty string means location of execution
inputpath    = 'inputfiles'

# File name for main input parameters
filename     = 'input.txt'

# File name for advanced/optional input parameters (optional)
filename_adv = 'input-adv.txt'

###############################################################################

# Print the SatQuMA header
# print_header()
#
# # Start clock and CPU timer
# tc00, tp00 = get_timings()
#
# # Retrieve input parameters
# protocol, main_params, adv_params = get_input(join(inputpath,filename),
#                                               join(inputpath,filename_adv))
#
# # Print input parameters
# if main_params['out']['tPrint']:
#     print('-'*80)
#     print('Security protocol:',protocol)
#     print('-'*80)
#     print_input(main_params,'Main')
#     print('-'*80)
#     print_input(adv_params,'Adv')
#     print('-'*80)
#
# ###############################################################################
#
# # Get atmospheric function (if required), else a dummy function is returned
# f_atm = get_f_atm(main_params['loss'])
#
# # Get bounds/constraints for the optimiser
# bounds, cons, options, x, xb = set_constraints(main_params['opt'],
#                                                main_params['fixed'],
#                                                adv_params['opt'],protocol)
#
# # Initialise counting/arrays
# ni, ci , x0i     = opt_arrays(main_params['iter'])
#
# # Generate output file headers based on input parameters
# header, opt_head = out_heads(protocol,main_params['opt']['tOptimise'],
#                              adv_params['opt']['method'])
# # Initialise output data arrays - arrays are sized based on the length of the
# # headers generated above
# fulldata, optdata, multidata = out_arrays(ni,header,opt_head,
#                                           main_params['opt']['tOptimise'],
#                                           main_params['out']['tdtOptData'])
#
#
# # ground_core_sites = {"London": [np.radians(51.5072),np.radians(-0.1276),["London"]], "Madrid" : [np.radians(40.4168), np.radians(-3.7038), ["Madrid"]],
# #                      "Barcelona": [np.radians(41.3874), np.radians(2.1686), ["Madrid"]]}
# #
# #
# # ground_station_sites = {"London": [np.radians(51.5072),np.radians(-0.1276)], "Madrid": [np.radians(40.4168), np.radians(-3.7038)]}
# #
# # Tij  = {("London", "Madrid"): 1350, ("London", "Barcelona"): 720, ("Madrid", "Barcelona"): 240, ("Madrid", "London"): 1350, ("Barcelona","London"): 720, ("Barcelona","Madrid"): 240}
#
#
# ground_core_sites = get_ground_core_stations()
#
# ground_station_sites = get_satellite_ground_stations()
#
# Tij = get_Tij()
#
# network = Network_Structure(ground_core_sites, ground_station_sites, Tij)
#
#
#
# # Get key!!!
# SKL_main_loop_2(main_params, adv_params, x, x0i, xb, ci, ni, f_atm, bounds, cons,
#                   options, header, opt_head, fulldata, optdata, multidata, satellite_trajectory_file = "new_satelliteElevAngle_London_110.csv", segragation_method = "ClashFullBypass", file_path="new_satelliteElevAngle",
#                                                      satellite_sites=list(site_height.keys()), satellite_RAAN=110)
# SKL_main_loop_2(main_params, adv_params, x, x0i, xb, ci, ni, f_atm, bounds, cons,
#                   options, header, opt_head, fulldata, optdata, multidata, satellite_trajectory_file = "new_satelliteElevAngle_London_110.csv", segragation_method = "ClashFullBypassTransmissionModulated", file_path="new_satelliteElevAngle",
#                                                      satellite_sites=list(site_height.keys()), satellite_RAAN=110, network_structure=network)
# "corrected_satellite_rates_random_allocation_n_2"
# SKL_main_loop(main_params,adv_params,x,x0i,xb,ci,ni,f_atm,bounds,cons,
#               options,header,opt_head,fulldata,optdata,multidata)
six_ground_stations = ["London", "Madrid", "Paris", "Berlin", "Athens", "Naples"]
seventeen_ground_stations = ["London", "Madrid", "Edinburgh", "Athens", "Barcelona", "Paris", "Nantes",
               "Lyon", "Lisbon", "Bern", "Freiburg", "Milan", "Florence", "Naples",
                "Dortmund" , "Berlin", "Ioannina"]
sixteen_ground_stations = ["London", "Madrid", "Edinburgh", "Athens", "Barcelona", "Paris", "Nantes",
               "Lyon", "Lisbon", "Bern", "Freiburg", "Florence", "Naples",
                "Dortmund" , "Berlin", "Ioannina"]
fifteen_ground_stations = ["London", "Madrid", "Edinburgh", "Athens", "Barcelona", "Paris", "Nantes",
                "Lisbon", "Bern", "Freiburg", "Florence", "Naples",
                "Dortmund" , "Berlin", "Ioannina"]
fourteen_ground_stations = ["London", "Madrid", "Edinburgh", "Athens", "Barcelona", "Paris", "Nantes",
                "Bern", "Freiburg", "Florence", "Naples",
                "Dortmund" , "Berlin", "Ioannina"]
thirteen_ground_stations = ["London", "Madrid", "Edinburgh", "Athens", "Barcelona", "Paris", "Nantes",
                "Bern", "Freiburg", "Florence", "Naples",
                 "Berlin", "Ioannina"]
twelve_ground_stations = ["London", "Madrid", "Edinburgh", "Athens", "Barcelona", "Paris", "Nantes",
                "Bern", "Florence", "Naples",
                 "Berlin", "Ioannina"]
eleven_ground_stations = ["London", "Madrid", "Edinburgh", "Athens", "Barcelona", "Paris", "Nantes",
                "Bern", "Florence", "Naples","Berlin"]
ten_ground_stations = ["London", "Madrid",  "Athens", "Barcelona", "Paris", "Nantes",
                "Bern", "Florence", "Naples","Berlin"]
nine_ground_stations = ["London", "Madrid",  "Athens","Paris", "Nantes",
                "Bern", "Florence", "Naples","Berlin"]

eight_ground_stations = ["London", "Madrid",  "Athens","Paris", "Nantes",
                "Bern", "Naples","Berlin"]
seven_ground_stations = ["London", "Madrid",  "Athens","Paris", "Nantes",
                "Bern", "Naples"]
five_ground_stations = ["London", "Madrid",  "Athens","Paris", "Naples"]
four_ground_stations = ["London", "Madrid",  "Athens","Paris"]
# 80,90,100, 110, 120,
three_ground_stations = ["London", "Madrid", "Athens"]
core_station_list =["London", "Birmingham", "Manchester", "Paris", "Marseille", "Frankfurt", "Dusseldorf", "Amsterdam", "Madrid", "Zurich", "Milan", "Stockholm", "Copenhagen", "Sofia", "Bucharest"]


def get_resulting_keys(file_input, file_output, ground_station_list):
    transmission_keys = pd.read_csv(file_input)
    possible_ids = transmission_keys["ID"].unique()
    key_rates = []
    for id in possible_ids:
        transmission_keys = transmission_keys[transmission_keys["ID"] == id].drop(["ID"], axis=1)
        for index, row in transmission_keys.iterrows():
            if row["ground_core_station"] in ground_station_list:
                key_rates.append({"ID": id, "ground_core_station": row["ground_core_station"],
                                  "satellite_path": row["satellite_path"], "capacity": row["capacity"]})
    dictionary_fieldnames = ["ID", "ground_core_station", "satellite_path", "capacity"]
    if os.path.isfile(file_output + '.csv'):
        with open(file_output + '.csv', mode='a') as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=dictionary_fieldnames)
            writer.writerows(key_rates)
    else:
        with open(file_output + '.csv', mode='a') as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=dictionary_fieldnames)
            writer.writeheader()
            writer.writerows(key_rates)


###############################################################################
# UNCOMMENT THIS FOR SATELLITE RATE CALCULATIONS FOR SIMPLE CASE
# Method of Segragation: choice from ["None", "ClashFixedTime", "ClashFullBypass", "ClashFullBypassTransmissionModulated", "ClashFullBypassKeyModulated"]
# Method of network segragation: choice from ["SingleConnection","DistanceBased", "ConnectionBased" ]
# net = Store_Network_Problem(segragation_method = "ClashFullBypassTransmissionModulated", RAAN_list = [80, 90, 100, 110, 120, 130], core_station_list =core_station_list, ground_station_list = sixteen_ground_stations, network_segragation = "SingleConnection", distance = None, n = 1)
# net.store_rate_satellite_ground_station_file(file_path = "Data_Centres_Satellite_Rate_Transmission_Modulated_fewer_core_sites_16", graph_id = 0)
# net.store_simple_Tij_file(file_path = "Data_Centres_Tij_Transmission_Modulated_fewer_core_sites_16", graph_id = 0)
# # mean, std = net.network.return_average_distance()
# # print("Mean Distance: " + str(mean) + ". STD Distance: " + str(std))
# # Stop clock and CPU timers
# get_resulting_keys(file_input = "corrected_satellites_rates_transmission_modulated_fewer_core_sites_18.csv", file_output ="corrected_satellites_rates_transmission_modulated_fewer_core_sites_3", ground_station_list= three_ground_stations)
# get_resulting_keys(file_input = "corrected_satellites_rates_transmission_modulated_fewer_core_sites_18.csv", file_output ="corrected_satellites_rates_transmission_modulated_fewer_core_sites_15", ground_station_list= fifteen_ground_stations)




# UNCOMMENT THIS FOR SATELLITE RATE CALCULATIONS FOR FULL OPTIMISATION
# net = Store_Network_Problem(segragation_method = "ClashFullBypassTransmissionModulated", RAAN_list = [80, 90, 100, 110, 120,130], core_station_list =None, ground_station_list = None, network_segragation = "ConnectionBased", distance = 650, n = 1)
# # net.store_rate_satellite_ground_station_file(file_path = "corrected_satellites_rates_transmission_modulated_full_range_fewer_core_sites_3", graph_id = 0)
# net.store_Tij_file(file_path = "New_Rates_Values/Data_Centres_Full_Problem_Tij_satellites_path_transmission_modulated_full_range_18", graph_id = 0)
# net.store_key_dict_file(file_path = "New_Rates_Values/Data_Centres_key_dict_transmission_modulated_full_range_18", graph_id = 0)
# net.store_core_site_keys(file_path = "New_Rates_Values/Data_Centres_core_sites_transmission_modulated_full_range_18", graph_id = 0)

# tc11, tp11 = get_timings()
#
# tc   = tc11-tc00      # Calculation duration from clock
# tp   = tp11-tp00      # Calculation duration from CPU
# print('\nFinal clock timer:',format_time(tc))
# print('Final CPU timer:  ',format_time(tp),'\n')
# print('All done!')






#################################### DISTANCE CALCULATION


# ground_core_sites = {"London": [np.radians(51.5072),np.radians(-0.1276),["London"]], "Madrid" : [np.radians(40.4168), np.radians(-3.7038), ["Madrid"]],
#                      "Barcelona": [np.radians(41.3874), np.radians(2.1686), ["Madrid"]]}
#
#
# ground_station_sites = {"London": [np.radians(51.5072),np.radians(-0.1276)], "Madrid": [np.radians(40.4168), np.radians(-3.7038)]}
#
# Tij  = {("London", "Madrid"): 1350, ("London", "Barcelona"): 720, ("Madrid", "Barcelona"): 240, ("Madrid", "London"): 1350, ("Barcelona","London"): 720, ("Barcelona","Madrid"): 240}

# core_station_list = None
# ground_station_list = three_ground_stations
# #
# ground_core_sites = get_ground_core_stations(core_station_list =core_station_list, ground_station_list = ground_station_list)
#
# ground_station_sites = get_satellite_ground_stations(ground_station_list = ground_station_list)
#
# Tij = get_Tij(core_station_list = core_station_list)
#
# network = Network_Structure(ground_core_sites, ground_station_sites, Tij)
#
#
# network.select_single_available_site()
# cost = network.calculate_cost_core_network_graph(cost_per_km=0.02)
# print(str(cost))
# cost = network.calculate_cost_core_network_graph(cost_per_km=0.001)
# print(str(cost))
# cost = network.calculate_cost_core_network_graph(cost_per_km=0.0001)
# print(str(cost))



#### Global Network Problem ######

nine_gs = ["Graz", "Johanessburg", "Sao Paulo", "Tokyo", "Auckland", "Mumbai","Xinglong", "Melborne", "Denver"]
core_9gs = [
    "London", "Manchester", "Amsterdam", "Stockholm", "Zurich", "Frankfurt", "Berlin", "Paris", "Madrid", "Milan",  # Connect to Graz
    "Johanessburg",  # Connects to itself
    "Sao Paulo", "Buenos Aires",  # Connects to Sao Paulo
    "Tokyo",  # Connects to itself
    "Auckland",  # Connects to itself
    "New Delhi", "Mumbai", "Bangalore",  # Connect to Mumbai
    "Beijing", "Shanghai", "Hong Kong", "Xinglong",  # Connect to Xinglong
    "Perth", "Adelade", "Melborne", "Sydney", "Brisbane",  # Connect to Melborne
    "LA", "Seattle", "Dallas", "Chicago", "Washington", "Jacksonville"  # Connect to Denver
]

ten_gs =  ["Frankfurt", "Graz", "Johanessburg", "Sao Paulo", "Tokyo", "Auckland", "Mumbai","Xinglong", "Melborne", "Denver"]
core_10gs = ['London', 'Manchester', 'Amsterdam', 'Stockholm', 'Zurich', 'Frankfurt',
 'Berlin', 'Paris', 'Madrid', 'Milan', 'Johanessburg', 'Sao Paulo',
 'Buenos Aires', 'Tokyo', 'Auckland', 'Mumbai', 'Beijing', 'Shanghai',
 'Hong Kong', 'Perth', 'Adelade', 'Melborne', 'Sydney', 'Brisbane',
 'LA', 'Seattle', 'Dallas', 'Chicago', 'Washington', 'Jacksonville']

eleven_gs  = ["London","Frankfurt", "Graz", "Johanessburg", "Sao Paulo", "Tokyo", "Auckland", "Mumbai","Xinglong", "Melborne", "Denver"]
core_11gs = ['London', 'Manchester', 'Amsterdam', 'Stockholm', 'Zurich', 'Frankfurt',
 'Berlin', 'Paris', 'Madrid', 'Milan', 'Johanessburg', 'Sao Paulo',
 'Buenos Aires', 'Tokyo', 'Auckland', 'Mumbai', 'Beijing', 'Shanghai',
 'Hong Kong', 'Perth', 'Adelade', 'Melborne', 'Sydney', 'Brisbane',
 'LA', 'Seattle', 'Dallas', 'Chicago', 'Washington', 'Jacksonville']

twelve_gs = ["London","Frankfurt", "Graz", "Johanessburg", "Sao Paulo", "Tokyo", "Auckland", "New Delhi", "Mumbai","Xinglong", "Melborne", "Denver"]
core_12gs = ['London', 'Manchester', 'Amsterdam', 'Stockholm', 'Zurich', 'Frankfurt',
 'Berlin', 'Paris', 'Madrid', 'Milan', 'Johanessburg', 'Sao Paulo',
 'Buenos Aires', 'Tokyo', 'Auckland', 'New Delhi', 'Mumbai', 'Bangalore',
 'Beijing', 'Shanghai', 'Hong Kong', 'Perth', 'Adelade', 'Melborne',
 'Sydney', 'Brisbane', 'LA', 'Seattle', 'Dallas', 'Chicago', 'Washington',
 'Jacksonville']

thirteen_gs = ["London","Frankfurt", "Graz", "Johanessburg", "Sao Paulo", "Tokyo", "Auckland", "New Delhi", "Mumbai","Bangalore", "Xinglong", "Melborne", "Denver"]
core_13gs = ['London', 'Manchester', 'Amsterdam', 'Stockholm', 'Zurich', 'Frankfurt',
 'Berlin', 'Paris', 'Madrid', 'Milan', 'Johanessburg', 'Sao Paulo',
 'Buenos Aires', 'Tokyo', 'Auckland', 'New Delhi', 'Mumbai', 'Bangalore',
 'Beijing', 'Shanghai', 'Hong Kong', 'Perth', 'Adelade', 'Melborne',
 'Sydney', 'Brisbane', 'LA', 'Seattle', 'Dallas', 'Chicago', 'Washington',
 'Jacksonville']

fourteen_gs = ["London","Frankfurt", "Graz", "Johanessburg", "Sao Paulo", "Tokyo", "Auckland", "New Delhi", "Mumbai","Bangalore", "Xinglong", "Melborne", "Perth","Denver"]
fifteen_gs = ["London","Frankfurt", "Graz", "Johanessburg", "Sao Paulo", "Tokyo", "Auckland", "New Delhi", "Mumbai","Bangalore", "Xinglong", "Melborne", "Perth", "Brisbane","Denver"]
sixteen_gs = ["London","Frankfurt", "Graz", "Johanessburg", "Sao Paulo", "Tokyo", "Auckland", "New Delhi", "Mumbai","Bangalore", "Xinglong", "Melborne", "Perth","Brisbane", "Albany","Denver"]
seventeen_gs = ["London","Frankfurt", "Graz", "Johanessburg", "Sao Paulo", "Tokyo", "Auckland", "New Delhi", "Mumbai","Bangalore", "Xinglong",  "Melborne", "Perth","Brisbane", "Albany","Nashville","Denver"]
gs18 = ["London","Frankfurt", "Graz", "Johanessburg", "Sao Paulo", "Tokyo", "Auckland", "New Delhi", "Mumbai","Bangalore", "Xinglong",  "Melborne", "Perth","Brisbane", "Albany","Nashville","Denver","Nanshan"]
# gs18 = ["London", "Brisbane","Frankfurt", "Graz", "Johanessburg" ]
# core_station_list = ["London","Brisbane","Frankfurt", "Graz", "Johanessburg"]
# gs18 = ["Auckland", "London"]
# core_station_list = ["Auckland","London"]
# global_gs = ["London","Frankfurt", "Graz", "Johanessburg", 
#                "Sao Paulo", "Tokyo", "Auckland", "New Delhi", 
#                "Mumbai","Bangalore", "Xinglong",  "Melborne", 
#                "Perth","Brisbane", "Albany", "Nashville",
#                "Denver", "Nanshan", "Toronto"]
# net = Store_Network_Problem(segragation_method = "ClashFullBypassTransmissionModulated", RAAN_list = [80,90,100,110,120,130], core_station_list =None, ground_station_list = None, network_segragation = "SingleConnection", distance = None, n = 2)
# net.store_rate_satellite_ground_station_file(file_path = "New_Rates_Values/Data_Centres_EU_Satellite_Rate_Transmission_Modulated_18", graph_id = 0)
# net.store_simple_Tij_file(file_path = "New_Rates_Values/Data_Centres_EUTij_Transmission_Modulated_18", graph_id = 0)
# net.store_Tij_file(file_path = "New_Rates_Values/Data_Centres_EU_Full_Problem_Tij_satellites_path_transmission_modulated_full_range_18", graph_id = 0)
# net.store_key_dict_file(file_path = "New_Rates_Values/Data_Centres_EU_key_dict_transmission_modulated_full_range_18", graph_id = 0)
# net.store_core_site_keys(file_path = "New_Rates_Values/Data_Centres_EU_core_sites_transmission_modulated_full_range_18", graph_id = 0)
# tot_t_steps = 24
# sat_count = 4
# RAAN = [20, 40, 60, 80, 100, 120, 140, 160, 180]
# RAAN = [80,90,100,110,120,130]
# interval = "9gs24hr"
# method = "none"

# if len(sys.argv) < 2 or len(sys.argv) > 2:
#     print("Error: Incorrect number of arguments.")
#     sys.exit(1)

# net = Store_Network_Problem(segragation_method = "ClashFullBypass", RAAN_list = [80], core_station_list =None, ground_station_list = None, network_segragation = "SingleConnection", distance = None, n = 3, is_local= False, file_prefix="SatelliteData/20241026/t0/80/1/global")
# net.store_rate_satellite_ground_station_file(file_path = "Result/MaxRate/Data_Centres_Global_Satellite_Rate_Key_Modulated_3")
# net = Store_Network_Problem(segragation_method = "None", RAAN_list = [80], core_station_list =core_13gs, ground_station_list = thirteen_gs, network_segragation = "SingleConnection", distance = None, n = 1, is_local= False, file_prefix="SatelliteData/18gs24hr/80/t0global1")
# net.store_simple_Tij_file(file_path = "Result/RequestRate_13")
# del net

# file_prefix = "10min/EU1hr10min4sat10deg"
# file_prefix = "10min/18gs24hr1hr10min10deg"
# satData_path = f"SatelliteData/{file_prefix}/{1}hr/80/t0global1"
# gs18 = ["London","Frankfurt", "Graz", "Johanessburg", "Sao Paulo", "Tokyo", "Auckland", "New Delhi", 
#         "Mumbai","Bangalore", "Xinglong",  "Melborne", "Perth","Brisbane", 
#         "Albany","Nashville","Denver","Nanshan"]
# global_topology = [
#     "Graz",
#     "Johanessburg",
#     "Sao Paulo",
#     "Tokyo",
#     "Auckland",
#     "Mumbai",
#     "Xinglong",
#     "Melborne",
#     "Denver"
# ]
# global_core = [
#     # Europe cities
#     "London","Manchester","Amsterdam","Stockholm","Zurich",
#     "Frankfurt","Berlin","Paris","Madrid","Milan","Graz",
#     # Specials
#     "Johanessburg","Sao Paulo","Buenos Aires","Tokyo","Auckland",
#     # India
#     "New Delhi","Mumbai","Bangalore",
#     # China
#     "Beijing","Shanghai","Hong Kong","Xinglong",
#     # Australia
#     "Perth","Adelade","Melborne","Sydney","Brisbane",
#     # US
#     "LA","Seattle","Dallas","Chicago","Washington","Jacksonville",
#     # US GS
#     "Albany","Denver","Nashville"
# ]
# net = Store_Network_Problem(0, segragation_method = "None", RAAN_list = [80], core_station_list =None, ground_station_list = gs18, network_segragation = "SingleConnection", distance = None, n = 1, is_local= False, file_prefix=satData_path)
# net.store_simple_Tij_file(file_path = "Result/Request/RequestRate_global")
# del net

# regional_clusters_topology = [
#     "London",
#     "Frankfurt",
#     "Graz",
#     "New Delhi",
#     "Mumbai",
#     "Bangalore",
#     "Melbourne",
#     "Perth",
#     "Brisbane"
# ]
# regional_core = [
#     # Europe
#     "London","Manchester","Amsterdam","Stockholm","Zurich",
#     "Frankfurt","Berlin","Paris","Madrid","Milan","Graz",
#     # India
#     "New Delhi","Mumbai","Bangalore",
#     # Australia
#     "Perth","Adelade","Melborne","Sydney","Brisbane",
# ]
# net = Store_Network_Problem(0, segragation_method = "None", RAAN_list = [80], core_station_list =None, ground_station_list = gs18, network_segragation = "SingleConnection", distance = None, n = 1, is_local= False, file_prefix=satData_path)
# net.store_simple_Tij_file(file_path = "Result/Request/core/RequestRate_regional")
# del net

# europe_topology = [
#     "London",
#     "Madrid",
#     "Athens",
#     "Paris",
#     "Nantes",
#     "Bern",
#     "Florence",
#     "Naples",
#     "Berlin"
# ]
file_prefix = "10min/EU1hr10min4sat10deg"
satData_path = f"SatelliteData/{file_prefix}/{1}hr/80/t0global1"
eu = ["London", "Madrid", "Edinburgh", "Athens", "Barcelona", "Paris", "Nantes",
               "Lyon", "Lisbon", "Bern", "Freiburg", "Milan", "Florence", "Naples",
                "Dortmund" , "Berlin", "Ioannina"]
eu_core = [
    # UK
    "London","Edinburgh","Manchester","Birmingham","Leeds",
    "Newcastle","Portsmouth",
    # Greece
    "Athens","Ioannina","Thessaloniki","Sofia","Bucharest",
    # Mainland
    "Madrid","Barcelona","Paris","Nantes","Lyon","Lisbon","Bern","Freiburg","Milan",
    "Florence","Naples","Frankfurt","Dortmund","Berlin","Munich","Dusseldorf",
    "Nurenburg","Leipzig","Stuttgart","Amsterdam","Malaga","Valencia","Porto",
    "Zurich","Geneva","Lucerne","Venice","Rome","Brussels","Luxembourg",
    "Stockholm","Copenhagen","Oslo", "Lille", "Marseille"
]
net = Store_Network_Problem(0, segragation_method = "None", RAAN_list = [80], core_station_list=None, ground_station_list=eu, network_segragation = "SingleConnection", distance = None, n = 1, is_local= True, file_prefix=satData_path)
net.store_Tij_file(file_path = "Result/Request/core/RequestRate_EU")
# net.store_simple_Tij_file(file_path = "Result/Request/RequestRate_EU")
del net

# combo3 = ["London", "Frankfurt", "Graz", "Johanessburg", "New Delhi", "Bangalore", "Xinglong", "Albany", "Nashville"]
# core3 = ["Amsterdam", "Bangalore", "Beijing", "Berlin", "Chicago", "Dallas", "Frankfurt", "Hong Kong", "Jacksonville",
#  "Johanessburg", "LA", "London", "Madrid", "Manchester", "Milan", "Mumbai", "New Delhi", "Paris", "Seattle",
#  "Shanghai", "Stockholm", "Washington", "Zurich"]
# net = Store_Network_Problem(segragation_method = "None", RAAN_list = [80], core_station_list =core3, ground_station_list = combo3, network_segragation = "SingleConnection", distance = None, n = 1, is_local= False, file_prefix="SatelliteData/18gs24hr/80/t0global1")
# net.store_simple_Tij_file(file_path = "Result/Request/RequestRate_9-3")
# del net

# combo4 = ["New Delhi", "Mumbai", "Xinglong", "Melborne", "Brisbane", "Albany", "Nashville", "Denver", "Nanshan"]
# core4 = ["Adelade", "Bangalore", "Beijing", "Brisbane", "Chicago", "Dallas", "Hong Kong", "Jacksonville", "LA",
#  "Melborne", "Mumbai", "Nanshan", "New Delhi", "Perth", "Seattle", "Shanghai", "Sydney", "Washington"]
# net = Store_Network_Problem(segragation_method = "None", RAAN_list = [80], core_station_list =core4, ground_station_list = combo4, network_segragation = "SingleConnection", distance = None, n = 1, is_local= False, file_prefix="SatelliteData/18gs24hr/80/t0global1")
# net.store_simple_Tij_file(file_path = "Result/Request/RequestRate_9-4")
# del net

# net = Store_Network_Problem(segragation_method = "None", RAAN_list = [80], core_station_list =core_11gs, ground_station_list = eleven_gs, network_segragation = "SingleConnection", distance = None, n = 1, is_local= False, file_prefix="SatelliteData/18gs/80/t0global1")
# net.store_simple_Tij_file(file_path = "Result/RequestRate_11")
# del net

# net = Store_Network_Problem(segragation_method = "None", RAAN_list = [80], core_station_list =core_12gs, ground_station_list = twelve_gs, network_segragation = "SingleConnection", distance = None, n = 1, is_local= False, file_prefix="SatelliteData/18gs/80/t0global1")
# net.store_simple_Tij_file(file_path = "Result/RequestRate_12")
# del net

# for t in range(0, tot_t_steps):
#     for r in RAAN:
#         for s in range(1, sat_count + 1):
#             print(f"CURRENT t = {t} --------- RAAN = {r} ----------- Satellite = {s}")
#             satData_path = f"SatelliteData/{interval}/{r}/t{t}global{s}"
#             # satData_path = f"SatelliteData/{interval}/{r}/t{t}global{s}"
#             net = Store_Network_Problem(segragation_method = "ClashFullBypass", RAAN_list = [r], core_station_list = core_9gs, ground_station_list = nine_gs, network_segragation = "SingleConnection", distance = None, n = 2, is_local= False, file_prefix=satData_path)
#             net.store_rate_satellite_ground_station_file(file_path = f"Result/{interval}/{method}/cc{sys.argv[1]}/Data_Centres_Global_Satellite_t{t}", sat_num = s)
#             if r == 80 and t == 0 and s == 1:
#                 net.store_simple_Tij_file(file_path = f"Result/{interval}/RequestRate2.csv")
#             del net

# for r in [80, 90]:
# for method in ["none", "key_modulated", "random_n_1", "random_n_2", "transmission_modulated"]:
# for method in ["none"]:#"random_n_1", "random_n_2", "transmission_modulated"]:
#     seg_method = "None"
#     n_c = 1
#     if method == "random_n_1":
#         seg_method = "ClashFullBypass"
#     elif method == "random_n_2":
#         seg_method = "ClashFullBypass"
#         n_c = 2
#     elif method == "key_modulated":
#         seg_method = "ClashFullBypassKeyModulated"
#     elif method == "transmission_modulated":
#         seg_method = "ClashFullBypassTransmissionModulated"
#     print(f"Starting with method of **********{method}********** with pre organized method of {seg_method}")
#     print(f"RUNNING=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
#     satData_path = f"SatelliteData/{interval}/global0"
#     # satData_path = f"SatelliteTrajectoryFiles/global"
#     net = Store_Network_Problem(segragation_method = seg_method, RAAN_list = [80, 90], core_station_list = core_9gs, ground_station_list = nine_gs, network_segragation = "SingleConnection", distance = None, n = n_c, is_local= False, file_prefix=satData_path)
#     net.store_rate_satellite_ground_station_file_single(file_path = f"Result/{interval}/{method}/cc{sys.argv[1]}/Data_Centres_Global_Satellite")
#     # net.store_rate_satellite_ground_station_file_single(file_path = f"Result/{interval}/none/original/Data_Centres_Global_Satellite")

#     # if method == "none":
#     #     net.store_simple_Tij_file(file_path = f"Result/{interval}/RequestRate.csv")

#     del net

# net.store_Tij_file(file_path = "New_Rates_Values/Data_Centres_EU_Full_Problem_Tij_satellites_path_transmission_modulated_full_range_17", graph_id = 0)
# net.store_key_dict_file(file_path = "New_Rates_Values/Data_Centres_EU_key_dict_transmission_modulated_full_range_17", graph_id = 0)
# net.store_core_site_keys(file_path = "New_Rates_Values/Data_Centres_EU_core_sites_transmission_modulated_full_range_17", graph_id = 0)
# net = Store_Network_Problem(segragation_method = "ClashFullBypass", RAAN_list = [80,90,100,110,120,130], core_station_list =None, ground_station_list = None, network_segragation = "SingleConnection", distance = None, n = 1)
# net.store_rate_satellite_ground_station_file(file_path = "New_Rates_Values/Data_Centres_EU_Satellite_Rate_Random_Allocation_n_1", graph_id = 0)
# net.store_simple_Tij_file(file_path = "New_Rates_Values/Data_Centres_EUTij_Random_Allocation_n_1", graph_id = 0)
# net.store_Tij_file(file_path = "New_Rates_Values/Data_Centres_EU_Full_Problem_Tij_satellites_path_transmission_modulated_full_range_16", graph_id = 0)
# net.store_key_dict_file(file_path = "New_Rates_Values/Data_Centres_EU_key_dict_transmission_modulated_full_range_16", graph_id = 0)
# net.store_core_site_keys(file_path = "New_Rates_Values/Data_Centres_EU_core_sites_transmission_modulated_full_range_16", graph_id = 0)
# net = Store_Network_Problem(segragation_method = "ClashFullBypass", RAAN_list = [80,90,100,110,120,130], core_station_list =None, ground_station_list = None, network_segragation = "SingleConnection", distance = None, n = 2)
# net.store_rate_satellite_ground_station_file(file_path = "New_Rates_Values/Data_Centres_EU_Satellite_Rate_Random_Allocation_n_2", graph_id = 0)
# net.store_simple_Tij_file(file_path = "New_Rates_Values/Data_Centres_EUTij_Random_Allocation_n_2", graph_id = 0)
# net.store_Tij_file(file_path = "New_Rates_Values/Data_Centres_EU_Full_Problem_Tij_satellites_path_transmission_modulated_full_range_15", graph_id = 0)
# net.store_key_dict_file(file_path = "New_Rates_Values/Data_Centres_EU_key_dict_transmission_modulated_full_range_15", graph_id = 0)
# net.store_core_site_keys(file_path = "New_Rates_Values/Data_Centres_EU_core_sites_transmission_modulated_full_range_15", graph_id = 0)
# net = Store_Network_Problem(segragation_method = "ClashFullBypassTransmissionModulated", RAAN_list = [80,90,100,110,120,130], core_station_list =None, ground_station_list = fourteen_ground_stations, network_segragation = "SingleConnection", distance = None, n = 2)
# net.store_rate_satellite_ground_station_file(file_path = "New_Rates_Values/Data_Centres_EU_Satellite_Rate_Transmission_Modulated_14", graph_id = 0)
# net.store_simple_Tij_file(file_path = "New_Rates_Values/Data_Centres_EUTij_Transmission_Modulated_14", graph_id = 0)
# net.store_Tij_file(file_path = "New_Rates_Values/Data_Centres_EU_Full_Problem_Tij_satellites_path_transmission_modulated_full_range_14", graph_id = 0)
# net.store_key_dict_file(file_path = "New_Rates_Values/Data_Centres_EU_key_dict_transmission_modulated_full_range_14", graph_id = 0)
# net.store_core_site_keys(file_path = "New_Rates_Values/Data_Centres_EU_core_sites_transmission_modulated_full_range_14", graph_id = 0)
# net = Store_Network_Problem(segragation_method = "ClashFullBypassTransmissionModulated", RAAN_list = [80,90,100,110,120,130], core_station_list =None, ground_station_list = thirteen_ground_stations, network_segragation = "SingleConnection", distance = None, n = 2)
# net.store_rate_satellite_ground_station_file(file_path = "New_Rates_Values/Data_Centres_EU_Satellite_Rate_Transmission_Modulated_13", graph_id = 0)
# net.store_simple_Tij_file(file_path = "New_Rates_Values/Data_Centres_EUTij_Transmission_Modulated_13", graph_id = 0)
# net.store_Tij_file(file_path = "New_Rates_Values/Data_Centres_EU_Full_Problem_Tij_satellites_path_transmission_modulated_full_range_13", graph_id = 0)
# net.store_key_dict_file(file_path = "New_Rates_Values/Data_Centres_EU_key_dict_transmission_modulated_full_range_13", graph_id = 0)
# net.store_core_site_keys(file_path = "New_Rates_Values/Data_Centres_EU_core_sites_transmission_modulated_full_range_13", graph_id = 0)
# net = Store_Network_Problem(segragation_method = "ClashFullBypassTransmissionModulated", RAAN_list = [80,90,100,110,120,130], core_station_list =None, ground_station_list = twelve_ground_stations, network_segragation = "SingleConnection", distance = None, n = 2)
# net.store_rate_satellite_ground_station_file(file_path = "New_Rates_Values/Data_Centres_EU_Satellite_Rate_Transmission_Modulated_12", graph_id = 0)
# net.store_simple_Tij_file(file_path = "New_Rates_Values/Data_Centres_EUTij_Transmission_Modulated_12", graph_id = 0)
# net.store_Tij_file(file_path = "New_Rates_Values/Data_Centres_EU_Full_Problem_Tij_satellites_path_transmission_modulated_full_range_12", graph_id = 0)
# net.store_key_dict_file(file_path = "New_Rates_Values/Data_Centres_EU_key_dict_transmission_modulated_full_range_12", graph_id = 0)
# net.store_core_site_keys(file_path = "New_Rates_Values/Data_Centres_EU_core_sites_transmission_modulated_full_range_12", graph_id = 0)
# net = Store_Network_Problem(segragation_method = "ClashFullBypassTransmissionModulated", RAAN_list = [80,90,100,110,120,130], core_station_list =None, ground_station_list = eleven_ground_stations, network_segragation = "SingleConnection", distance = None, n = 2)
# net.store_rate_satellite_ground_station_file(file_path = "New_Rates_Values/Data_Centres_EU_Satellite_Rate_Transmission_Modulated_11", graph_id = 0)
# net.store_simple_Tij_file(file_path = "New_Rates_Values/Data_Centres_EUTij_Transmission_Modulated_11", graph_id = 0)
# net.store_Tij_file(file_path = "New_Rates_Values/Data_Centres_EU_Full_Problem_Tij_satellites_path_transmission_modulated_full_range_11", graph_id = 0)
# net.store_key_dict_file(file_path = "New_Rates_Values/Data_Centres_EU_key_dict_transmission_modulated_full_range_11", graph_id = 0)
# net.store_core_site_keys(file_path = "New_Rates_Values/Data_Centres_EU_core_sites_transmission_modulated_full_range_11", graph_id = 0)
# net = Store_Network_Problem(segragation_method = "ClashFullBypassTransmissionModulated", RAAN_list = [80,90,100,110,120,130], core_station_list =None, ground_station_list = ten_ground_stations, network_segragation = "SingleConnection", distance = None, n = 2)
# net.store_rate_satellite_ground_station_file(file_path = "New_Rates_Values/Data_Centres_EU_Satellite_Rate_Transmission_Modulated_10", graph_id = 0)
# net.store_simple_Tij_file(file_path = "New_Rates_Values/Data_Centres_EUTij_Transmission_Modulated_10", graph_id = 0)
# net.store_Tij_file(file_path = "New_Rates_Values/Data_Centres_EU_Full_Problem_Tij_satellites_path_transmission_modulated_full_range_10", graph_id = 0)
# net.store_key_dict_file(file_path = "New_Rates_Values/Data_Centres_EU_key_dict_transmission_modulated_full_range_10", graph_id = 0)
# net.store_core_site_keys(file_path = "New_Rates_Values/Data_Centres_EU_core_sites_transmission_modulated_full_range_10", graph_id = 0)
# net = Store_Network_Problem(segragation_method = "ClashFullBypassTransmissionModulated", RAAN_list = [80,90,100,110,120,130], core_station_list =None, ground_station_list =nine_ground_stations, network_segragation = "SingleConnection", distance = None, n = 2)
# net.store_rate_satellite_ground_station_file(file_path = "New_Rates_Values/Data_Centres_EU_Satellite_Rate_Transmission_Modulated_9", graph_id = 0)
# net.store_simple_Tij_file(file_path = "New_Rates_Values/Data_Centres_EUTij_Transmission_Modulated_9", graph_id = 0)
# net.store_Tij_file(file_path = "New_Rates_Values/Data_Centres_EU_Full_Problem_Tij_satellites_path_transmission_modulated_full_range_9", graph_id = 0)
# net.store_key_dict_file(file_path = "New_Rates_Values/Data_Centres_EU_key_dict_transmission_modulated_full_range_9", graph_id = 0)
# net.store_core_site_keys(file_path = "New_Rates_Values/Data_Centres_EU_core_sites_transmission_modulated_full_range_9", graph_id = 0)
#
# net = Store_Network_Problem(segragation_method = "ClashFullBypassTransmissionModulated", RAAN_list = [80,90,100,110,120,130], core_station_list =None, ground_station_list =eight_ground_stations, network_segragation = "SingleConnection", distance = None, n = 2)
# net.store_rate_satellite_ground_station_file(file_path = "New_Rates_Values/Data_Centres_EU_Satellite_Rate_Transmission_Modulated_8", graph_id = 0)
# net.store_simple_Tij_file(file_path = "New_Rates_Values/Data_Centres_EUTij_Transmission_Modulated_8", graph_id = 0)
# net.store_Tij_file(file_path = "New_Rates_Values/Data_Centres_EU_Full_Problem_Tij_satellites_path_transmission_modulated_full_range_8", graph_id = 0)
# net.store_key_dict_file(file_path = "New_Rates_Values/Data_Centres_EU_key_dict_transmission_modulated_full_range_8", graph_id = 0)
# net.store_core_site_keys(file_path = "New_Rates_Values/Data_Centres_EU_core_sites_transmission_modulated_full_range_8", graph_id = 0)
#
# net = Store_Network_Problem(segragation_method = "ClashFullBypassTransmissionModulated", RAAN_list = [80,90,100,110,120,130], core_station_list =None, ground_station_list =seven_ground_stations, network_segragation = "SingleConnection", distance = None, n = 2)
# net.store_rate_satellite_ground_station_file(file_path = "New_Rates_Values/Data_Centres_EU_Satellite_Rate_Transmission_Modulated_7", graph_id = 0)
# net.store_simple_Tij_file(file_path = "New_Rates_Values/Data_Centres_EUTij_Transmission_Modulated_7", graph_id = 0)
# net.store_Tij_file(file_path = "New_Rates_Values/Data_Centres_EU_Full_Problem_Tij_satellites_path_transmission_modulated_full_range_7", graph_id = 0)
# net.store_key_dict_file(file_path = "New_Rates_Values/Data_Centres_EU_key_dict_transmission_modulated_full_range_7", graph_id = 0)
# net.store_core_site_keys(file_path = "New_Rates_Values/Data_Centres_EU_core_sites_transmission_modulated_full_range_7", graph_id = 0)
#
# net = Store_Network_Problem(segragation_method = "ClashFullBypassTransmissionModulated", RAAN_list = [80,90,100,110,120,130], core_station_list =None, ground_station_list =six_ground_stations, network_segragation = "SingleConnection", distance = None, n = 2)
# net.store_rate_satellite_ground_station_file(file_path = "New_Rates_Values/Data_Centres_EU_Satellite_Rate_Transmission_Modulated_6", graph_id = 0)
# net.store_simple_Tij_file(file_path = "New_Rates_Values/Data_Centres_EUTij_Transmission_Modulated_6", graph_id = 0)
# net.store_Tij_file(file_path = "New_Rates_Values/Data_Centres_EU_Full_Problem_Tij_satellites_path_transmission_modulated_full_range_6", graph_id = 0)
# net.store_key_dict_file(file_path = "New_Rates_Values/Data_Centres_EU_key_dict_transmission_modulated_full_range_6", graph_id = 0)
# net.store_core_site_keys(file_path = "New_Rates_Values/Data_Centres_EU_core_sites_transmission_modulated_full_range_6", graph_id = 0)
#
# net = Store_Network_Problem(segragation_method = "ClashFullBypassTransmissionModulated", RAAN_list = [80,90,100,110,120,130], core_station_list =None, ground_station_list =five_ground_stations, network_segragation = "SingleConnection", distance = None, n = 2)
# net.store_rate_satellite_ground_station_file(file_path = "New_Rates_Values/Data_Centres_EU_Satellite_Rate_Transmission_Modulated_5", graph_id = 0)
# net.store_simple_Tij_file(file_path = "New_Rates_Values/Data_Centres_EUTij_Transmission_Modulated_5", graph_id = 0)
# net.store_Tij_file(file_path = "New_Rates_Values/Data_Centres_EU_Full_Problem_Tij_satellites_path_transmission_modulated_full_range_5", graph_id = 0)
# net.store_key_dict_file(file_path = "New_Rates_Values/Data_Centres_EU_key_dict_transmission_modulated_full_range_5", graph_id = 0)
# net.store_core_site_keys(file_path = "New_Rates_Values/Data_Centres_EU_core_sites_transmission_modulated_full_range_5", graph_id = 0)
#
# net = Store_Network_Problem(segragation_method = "ClashFullBypassTransmissionModulated", RAAN_list = [80,90,100,110,120,130], core_station_list =None, ground_station_list =four_ground_stations, network_segragation = "SingleConnection", distance = None, n = 2)
# net.store_rate_satellite_ground_station_file(file_path = "New_Rates_Values/Data_Centres_EU_Satellite_Rate_Transmission_Modulated_4", graph_id = 0)
# net.store_simple_Tij_file(file_path = "New_Rates_Values/Data_Centres_EUTij_Transmission_Modulated_4", graph_id = 0)
# net.store_Tij_file(file_path = "New_Rates_Values/Data_Centres_EU_Full_Problem_Tij_satellites_path_transmission_modulated_full_range_4", graph_id = 0)
# net.store_key_dict_file(file_path = "New_Rates_Values/Data_Centres_EU_key_dict_transmission_modulated_full_range_4", graph_id = 0)
# net.store_core_site_keys(file_path = "New_Rates_Values/Data_Centres_EU_core_sites_transmission_modulated_full_range_4", graph_id = 0)
#
# net = Store_Network_Problem(segragation_method = "ClashFullBypassTransmissionModulated", RAAN_list = [80,90,100,110,120,130], core_station_list =None, ground_station_list =three_ground_stations, network_segragation = "SingleConnection", distance = None, n = 2)
# net.store_rate_satellite_ground_station_file(file_path = "New_Rates_Values/Data_Centres_EU_Satellite_Rate_Transmission_Modulated_3", graph_id = 0)
# net.store_simple_Tij_file(file_path = "New_Rates_Values/Data_Centres_EUTij_Transmission_Modulated_3", graph_id = 0)
# net.store_Tij_file(file_path = "New_Rates_Values/Data_Centres_EU_Full_Problem_Tij_satellites_path_transmission_modulated_full_range_3", graph_id = 0)
# net.store_key_dict_file(file_path = "New_Rates_Values/Data_Centres_EU_key_dict_transmission_modulated_full_range_3", graph_id = 0)
# net.store_core_site_keys(file_path = "New_Rates_Values/Data_Centres_EU_core_sites_transmission_modulated_full_range_3", graph_id = 0)

# net.store_simple_Tij_file(file_path = "New_Rates_Values/Data_Centres_GlobalTij_Key_Modulated_18", graph_id = 0)
# net = Store_Network_Problem(segragation_method = "ClashFullBypass", RAAN_list = [80,90,100,110,120,130], core_station_list =None, ground_station_list = None, network_segragation = "SingleConnection", distance = None, n = 1)
# net.store_rate_satellite_ground_station_file(file_path = "New_Rates_Values/Data_Centres_Global_Satellite_Rate_Random_Allocation_n_1_18", graph_id = 0)
# net.store_simple_Tij_file(file_path = "New_Rates_Values/Data_Centres_GlobalTij_Random_Allocation_n_1_18", graph_id = 0)
# net = Store_Network_Problem(segragation_method = "ClashFullBypass", RAAN_list = [110, 120, 130], core_station_list =None, ground_station_list = None, network_segragation = "SingleConnection", distance = None, n = 2)
# net.store_rate_satellite_ground_station_file(file_path = "New_Rates_Values/Data_Centres_Global_Satellite_Rate_Random_Allocation_n_2_18_2", graph_id = 0)
# net.store_simple_Tij_file(file_path = "New_Rates_Values/Data_Centres_GlobalTij_Random_Allocation_n_2_18", graph_id = 0)
# net = Store_Network_Problem(segragation_method = "None", RAAN_list = [80,90,100,110,120,130], core_station_list =None, ground_station_list = None, network_segragation = "SingleConnection", distance = None, n = 2)
# net.store_rate_satellite_ground_station_file(file_path = "New_Rates_Values/Data_Centres_Global_Satellite_Rate_No_Clash_18", graph_id = 0)
# net.store_simple_Tij_file(file_path = "New_Rates_Values/Data_Centres_GlobalTij_No_Clash_18", graph_id = 0)



# net = Store_Network_Problem(segragation_method = "ClashFullBypassTransmissionModulated", RAAN_list = [80, 90, 100, 110, 120, 130], core_station_list =None, ground_station_list = None, network_segragation = "SingleConnection", distance = None, n = 1)
# # net.store_rate_satellite_ground_station_file(file_path = "Data_Centres_Global_Satellite_Rate_Transmission_Modulated_new_Chicago_17", graph_id = 0)
# net.store_simple_Tij_file(file_path = "Data_Centres_Global_Tij_Transmission_Modulated_new_Chicago_18", graph_id = 0)


# net = Store_Network_Problem(segragation_method = "ClashFullBypassTransmissionModulated", RAAN_list = [80, 90, 100, 110, 120,130], core_station_list =None, ground_station_list = seventeen_gs, network_segragation = "ConnectionBased", distance = None, n = 1)
# # # net.store_rate_satellite_ground_station_file(file_path = "corrected_satellites_rates_transmission_modulated_full_range_fewer_core_sites_3", graph_id = 0)
# net.store_Tij_file(file_path = "Data_Centres_Global_10_Years_Full_Problem_Tij_satellites_path_transmission_modulated_full_range", graph_id = 0)
# net.store_key_dict_file(file_path = "Data_Centres_Global_10_Years_key_dict_transmission_modulated_full_range", graph_id = 0)
# net.store_core_site_keys(file_path = "Data_Centres_Global_10_Years_core_sites_transmission_modulated_full_range", graph_id = 0)


# core_station_list = None
# ground_station_list = None
# #
# ground_core_sites = get_ground_core_stations(core_station_list =core_station_list, ground_station_list = ground_station_list)

# ground_station_sites = get_satellite_ground_stations(ground_station_list = ground_station_list)

# Tij = get_Tij(core_station_list = core_station_list)

# network = Network_Structure(ground_core_sites, ground_station_sites, Tij)


# network.select_single_available_site()
# cost = network.calculate_cost_core_network_graph(cost_per_km=0.02)
# print(str(cost))
# # cost = network.calculate_cost_core_network_graph(cost_per_km=0.001)
# # print(str(cost))
# cost = network.calculate_cost_core_network_graph(cost_per_km=0.0001)
# print(str(cost))
