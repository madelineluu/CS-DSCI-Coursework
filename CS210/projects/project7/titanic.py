import matplotlib.pyplot as plt
import csv
import statistics as stat
# Write your functions here


def load_data(file_name: str, types: dict) -> dict:
    with open(file_name, 'r') as csvfile:
        reader = csv.reader(csvfile, delimiter=",")
        titles = next(reader)

        outer_dict = {}
        for key,val in types.items():
            outer_dict[key,val] = []
        for line in reader:
            for key,val in types.items():
                index = titles.index(key)
                outer_dict[key,val].append(val(line[index]))

    return outer_dict


def summarize(data: dict):
    for key, value in data.items():
        if type(data[key][0]) != str:
            print('Statistics for {}:'.format(key[0]))
            print('min:'.rjust(8), '{:.1f}'.format(min(data[key])).rjust(6))
            print('max:'.rjust(8), '{:.1f}'.format(max(data[key])).rjust(6))
            print('mean:'.rjust(8), '{:.1f}'.format(stat.mean(data[key])).rjust(6))
            print('stdev:'.rjust(8), '{:.1f}'.format(stat.stdev(data[key])).rjust(6))
            print('mode:'.rjust(8), '{:.1f}'.format(stat.mode(data[key])).rjust(6))

        else:
            print('Statistics for {}:'.format(key[0]))    
            print('Number of unique values:'.rjust(24), '{}'.format(len(set(value))).ljust(0))
            print('Most common value:'.rjust(24), '{}'.format(stat.mode(value)).ljust(0))


def pearson_corr(x: list, y: list) -> float:
    if type(x[0]) != str:
        if len(x) == len(y):
            covariance = 0
            mean_x = stat.mean(x)
            mean_y = stat.mean(y)
            
            for i in range(len(x)):
                covariance += 1/(len(x)-1) * ((x[i] - mean_x) * (y[i] - mean_y))
            
            std_dev_x = stat.stdev(x)
            std_dev_y = stat.stdev(y)
            
            r = covariance / (std_dev_x * std_dev_y)
            r = round(r, 2)
        else:
            raise ValueError('The list parameters must have the same number of elements.')
    else:
        raise ValueError('pearson_corr only works with int or float lists.')
    
    return r


def survivor_vis(data:dict, col_1:tuple, col_2:tuple) -> plt:
    
    figure = plt.figure(figsize=(8,4))

    # Find indices of when 'Survived(1)' or 'Died(0)'
    # Enumerate list of 'Survived' data and accumulate list of indices for each condition
    survived_indices = [idx for idx, value in enumerate(data[('Survived', int)]) if value==1]
    died_indices = [idx for idx, value in enumerate(data[('Survived', int)]) if value==0]


    # Plot survivors
    survivor_x = [data[col_1][i] for i in survived_indices]
    survivor_y = [data[col_2][i] for i in survived_indices]

    plt.scatter(survivor_x, survivor_y, marker='o', c='green', label='Survived')
    

    # Plot non-survivors
    died_x = [data[col_1][i] for i in died_indices]
    died_y = [data[col_2][i] for i in died_indices]

    plt.scatter(died_x, died_y, marker='x', c='red', label='Died')


    plt.title('Survival of Titanic Passengers')
    plt.xlabel('{}'.format(col_1[0]))
    plt.ylabel('{}'.format(col_2[0]))
    plt.legend()
    plt.savefig(f'scatter_{col_1[0]}_{col_2[0]}.png'.format(col_1[0], col_2[0]))
    plt.show(block=False)




# ------ You shouldn't have to modify main --------
def main():
    """Main program driver for Project 3."""

    # 3.1 Load the dataset
    titanic_types = {'PassengerId': int, 'Survived': int, 'Pclass': int,
                     'Sex': str, 'Age': float, 'SibSp': int, 'Parch': int,
                     'Fare': float, 'Embarked': str, 'FamilySize': int,
                     'age_group': str}
    data = load_data("titanic_clean.csv", titanic_types)
    
    # 3.2 Print informative summaries
    print("\nPart 3.2")
    summarize(data)

    
    print("\nPart 3.3")
    # 3.3 Compute correlations between age and survival
    corr_age_survived = pearson_corr(data[('Age', float)],
                                     data[('Survived', int)])
    print(f'Correlation between age and survival is {corr_age_survived:3.2f}')

    # 3.3 Correlation between fare and survival
    corr_fare_survived = pearson_corr(data[('Fare', float)],
                                      data[('Survived', int)])
    print(f'Correlation between fare and survival is {corr_fare_survived:3.2f}')

    # 3.3 Correlation between family size and survival
    corr_fare_survived = pearson_corr(data[('FamilySize', int)],
                                      data[('Survived', int)])
    print(f'Correlation between family size and survival is'
          f' {corr_fare_survived:3.2f}')

    # 3.4 Visualize results
    fig = survivor_vis(data, ('Age', float), ('Fare', float))
    fig = survivor_vis(data, ('Age', float), ('Pclass', int))
    fig = survivor_vis(data, ('Age', float), ('Parch', int))


if __name__ == "__main__":
    main()
