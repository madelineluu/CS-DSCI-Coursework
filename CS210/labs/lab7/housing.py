import matplotlib.pyplot as plt
import csv

def read_data(file_name):
    #your implementation goes here
    with open(file_name, 'r') as csvfile:
        reader = csv.reader(csvfile, delimiter=",")
        fields = next(reader)

        outer_dict = {}

        for line in reader:
            key = (line[0], line[1])
            inner_dict = {}
            for i in range(3, len(fields)):
                inner_dict[fields[i]] = line[i]
            outer_dict[key] = inner_dict

    return outer_dict


def create_total_score(data_dict):
    # your implementation goes here
    for city_dict in data_dict.values():
        total = 0
        for field in city_dict.values():
            total += float(field)
        city_dict['Total score'] = round(total, 2)


# define auxiliary functions here
def extract_column(data_dict, col_name): 
    column = [[float(city_dict)[col_name]] for city_dict in data_dict.values()]
    
    return column

            
def plot_data(data_dict):
    # your implementation goes here
    x = extract_column(data_dict, 'Housing')
    y = extract_column(data_dict, 'Cost_of_Living')

    figure = plt.figure(figsize=(16,8))
    plt.scatter(x, y, marker='x', c='green')
    plt.title('Housing vs. Cost of Living')
    plt.xlabel('Housing')
    plt.ylabel('Cost of Living')
    plt.savefig(f'scatter_H_C.png')
    plt.show()


if __name__ == "__main__":
    # the main conditional execution
    # print(read_data('city-scores.csv'))
    housing_dict = read_data('city-scores.csv')
    plot_data(housing_dict)