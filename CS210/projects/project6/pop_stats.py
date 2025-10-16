# CS 210 Winter 2024 Proj 6 Population Stats
# Author: Madeline Luu
# Credits:
# Description: Return statistics from data stored in JSON file


import json
import statistics as stat

def filter_arr(an_arr:list, low_lim=0) -> list:
    """
    Filters arrays to contain only items above a given limit.

    """
    filtered = [item for item in an_arr if item > low_lim]
    return filtered



def read_data(file_name: str, keys: list) -> list:
    """
    Opens and reads JSON file and returns data as lists categorized by given list of 
    keys. 
    """

    with open(file_name, 'r') as file:
        data = json.load(file)  

        return [[item[key] for item in data] for key in keys]


def stats(an_array: list) -> dict:
    
    stats_dict = {
        'min': round(min(an_array), 2), 
        'max': round(max(an_array), 2), 
        'range': round(max(an_array) - min(an_array), 2),
        'mean': round(stat.mean(an_array), 2), 
        'mode': round(stat.mode(an_array), 2),
        'var': round(stat.variance(an_array), 2), 
        'stdev': round(stat.stdev(an_array), 2)
    }
    return stats_dict


def print_stats(file_name: str) -> None:
    """
    Opens JSON file, computes stats, and displays as table
    """
    [pop, growth, dens] = read_data(file_name, ["pop2023", "growth", "density"])
    filtered_pop = filter_arr(pop, low_lim = 10000)
    pop_stats = stats(filtered_pop)
    pop_list = [i for i in pop_stats.values()]
    growth_stats = stats(growth)
    growth_list = [i for i in growth_stats.values()]
    dens_stats = stats(dens)
    dens_list = [i for i in dens_stats.values()]

    print("            +-------------+-------------+-------------+-------------+-------------+-------------+-------------+")
    print("            |min          |max          |range        |mean         |mode         |variance     |st.dev.      |")
    print("            +-------------+-------------+-------------+-------------+-------------+-------------+-------------+")
    print("population  |"+str(pop_list[0]).ljust(13)+"|"+str(pop_list[1]).ljust(13)+"|"+str(pop_list[2]).ljust(13)+"|"+str(pop_list[3]).ljust(13)+"|"+str(pop_list[4]).ljust(13)+"|"+str(pop_list[5]).ljust(13)+"|"+str(pop_list[6]).ljust(13)+"|")
    print("            +-------------+-------------+-------------+-------------+-------------+-------------+-------------+")
    print("growth      |"+str(growth_list[0]).ljust(13)+"|"+str(growth_list[1]).ljust(13)+"|"+str(growth_list[2]).ljust(13)+"|"+str(growth_list[3]).ljust(13)+"|"+str(growth_list[4]).ljust(13)+"|"+str(growth_list[5]).ljust(13)+"|"+str(growth_list[6]).ljust(13)+"|")
    print("            +-------------+-------------+-------------+-------------+-------------+-------------+-------------+")
    print("density     |"+str(dens_list[0]).ljust(13)+"|"+str(dens_list[1]).ljust(13)+"|"+str(dens_list[2]).ljust(13)+"|"+str(dens_list[3]).ljust(13)+"|"+str(dens_list[4]).ljust(13)+"|"+str(dens_list[5]).ljust(13)+"|"+str(dens_list[6]).ljust(13)+"|")
    print("            +-------------+-------------+-------------+-------------+-------------+-------------+-------------+")


if __name__ == "__main__":
    print_stats('population.json')