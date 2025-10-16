# CS 210 Winter 2024 Proj 6 Data Plotting
# Author: Madeline Luu
# Credits:
# Description: Plot data from JSON file


import json
import matplotlib.pyplot as plt
from pop_stats import read_data, filter_arr



def plot_pop_data(pop, lat, lon):
    pop_scaled = [item/1000 for item in pop]
    plt.scatter(lon, lat, s=pop_scaled)
    plt.show()
    
    
def plot_hist(data, n_bins=10):
    plt.hist(data, n_bins)
    plt.xlabel('Population')
    plt.ylabel('Count')
    plt.title('Density Histogram')
    plt.show()
    


if __name__ == "__main__":
    file_name = "population.json"
    
    [pop, lat, lon, growth, dens] = read_data(file_name, ["pop2023", "lat", "lng", "growth", "density"])
    
    plot_pop_data(pop, lat, lon)
    
    pop = filter_arr(pop, 10000)

    plot_hist(dens)

