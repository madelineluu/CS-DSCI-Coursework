# CS 210 Winter 2024 Lab 6
# Author: Madeline Luu
# Credits:
# Description: Work with files

import statistics as stat
import matplotlib.pyplot as plt

def read_data(file_name: str) -> list:
    """
    Open and read the file with open(filename, mode) as myFile
    
    """
    with open('file_name', 'r') as myFile:
        # for each line in input, split into a list
        values = [aLine.strip().split(',') for aLine in myFile]
        return values


def list_to_dict(a_list: list) -> dict:
    result_dict = {}
    # for item in a_list:
    #     year = int(item[0][:4])
    #     rainfall = float(item[1])
    #     result_dict[year] = rainfall

    result_dict = {int(item[0][:4]): float(item[1]) for item in a_list}
    return result_dict


def dict_to_list(a_dict: dict) -> list:
    result_list = [[year, rainfall] for year, rainfall in a_dict.items()]
    return result_list


def mean_rainfall(values: list) -> float:
    rain = [rain for year, rain in values]
    return stat.mean(rain)


def plot_rainfall(a_list: list) -> None:

    avg_monthly_rain = [rain for year, rain in a_list]
    years = []

    plt.plot(years, avg_monthly_rain)
    plt.xlabel('Year')
    plt.ylabel('Average Monthly Rain')
    plt.axhline(y=mean_rainfall(a_list), color='r', linestyle=':')
    plt.show()


def high_rain_years(a_list: list) -> list:
    high_rain = [year for year, rain in a_list if rain >= 1.5 * mean_rainfall(a_list)]
    return high_rain


def percentage_increase(file_name):
    data = read_data(file_name)
    dict_data = list_to_dict(data)
    list_data = dict_to_list(dict_data)
    mean = mean_rainfall(list_data)


    out_file = open('out.txt', 'w')
    for year, rainfall in list_data:
        out_file.write("Year:" {year}, 'Average Rainfall in Inches:' { dict_data[year] }, 'Percentage Increase Over Mean:' { ((rain - mean)/mean)*100 }\n 'for each year in high_rain_years')

    return out

    

if __name__ == '__main__':
    # print(read_data('november_rain.csv'))
    data = read_data('november_rain.csv')
    dict_data = list_to_dict(data)
    list_data = dict_to_list(dict_data)
    mean = mean_rainfall(list_data)
    plot_rainfall(list_data)

