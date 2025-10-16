import matplotlib.pyplot as plt
from titanic import load_data

def main():

    # Load data
    titanic_types = {'PassengerId': int, 'Survived': int, 'Pclass': int,
                     'Sex': str, 'Age': float, 'SibSp': int, 'Parch': int,
                     'Fare': float, 'Embarked': str, 'FamilySize': int,
                     'age_group': str}
    data = load_data("titanic_clean.csv", titanic_types)
    
        
    figure = plt.figure(figsize=(3, 4))

    # Find indices of when 'Survived(1)' or 'Died(0)'
    # Enumerate list of 'Survived' data and accumulate list of indices for each condition
    survived_indices = [idx for idx, value in enumerate(data[('Survived', int)]) if value==1]
    died_indices = [idx for idx, value in enumerate(data[('Survived', int)]) if value==0]


    # Organize class 1, 2, 3 survivors
    survivor_1 = [data[('Pclass', int)][i] for i in survived_indices if data[('Pclass', int)][i] == 1]
    survivor_2 = [data[('Pclass', int)][i] for i in survived_indices if data[('Pclass', int)][i] == 2]
    survivor_3 = [data[('Pclass', int)][i] for i in survived_indices if data[('Pclass', int)][i] == 3]



    # Organize 1, 2, 3 non-survivors
    died_1 = [data[('Pclass', int)][i] for i in died_indices if data[('Pclass', int)][i] == 1]
    died_2 = [data[('Pclass', int)][i] for i in died_indices if data[('Pclass', int)][i] == 2]
    died_3 = [data[('Pclass', int)][i] for i in died_indices if data[('Pclass', int)][i] == 3]


    # Define counts
    x = [1, 2, 3]
    bar1 = [len(survivor_1), len(survivor_2), len(survivor_3)]
    bar2 = [len(died_1), len(died_2), len(died_3)]


    # Plot count bars
    plt.bar(x, bar1, label='Survived', color='green')
    plt.bar(x, bar2, label='Died', bottom=bar1, color='red')

    plt.title('Count of survivors by class')
    plt.xticks(x)
    plt.xlabel('Class')
    plt.ylabel('Count')
    plt.legend()
    plt.savefig(f'stacked_count_by_class.png')
    plt.show(block=False)


    # Percentage plot
    count_1 = len([idx for idx, value in enumerate(data[('Pclass', int)]) if value==1])
    count_2 = len([idx for idx, value in enumerate(data[('Pclass', int)]) if value==2])
    count_3 = len([idx for idx, value in enumerate(data[('Pclass', int)]) if value==3])

    percent_bar1 = [len(survivor_1) * 100 / count_1 , len(survivor_2) * 100 / count_2, len(survivor_3) * 100 / count_3]
    percent_bar2 = [len(died_1) * 100 / count_1, len(died_2) * 100 / count_2, len(died_3) * 100 / count_3]

    figure = plt.figure(figsize=(3, 4))
    plt.bar(x, percent_bar1, label='Survived', color='green')
    plt.bar(x, percent_bar2, label='Died', bottom=percent_bar1, color='red')

    plt.title('Percent of survivors by class')
    plt.xticks(x)
    plt.xlabel('Class')
    plt.ylabel('Percent')
    plt.legend()
    plt.savefig(f'stacked_percent_by_class.png')
    plt.show(block=False)

if __name__ == "__main__":
    main()
