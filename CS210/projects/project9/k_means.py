import random
import math as m
import csv
import matplotlib.pyplot as plt
from statistics import mean


def load_numerical_data(filename: str, column_titles: list) -> dict:
    """Load data from a CSV file and return a dictionary with keys being the
    row number and values as tuples of the data in each row, converted to float.

    Args:
        filename: The name of the CSV file to load.
        column_titles: A list of columns to load.

    Returns:
        A dictionary where each element corresponds to a data point, with keys 
        corresponding to the row number and values as a tuple of floats.

    Example:
        If column_titles = ['Col1', 'Col3'], and the CSV file has the following data:
            Col1, Col2, Col3
             2.4,  5.6,  7.8
            10.0, 42.5, -3.2
            31.4,  0.5, 12.3
        Then the return dictionary will be:
            {0: (2.4, 7.8), 1: (10, -3.2), 2: (31.4, 12.3)}
    """
    with open(filename, 'r') as csvfile:
        reader = csv.DictReader(csvfile, delimiter=",")     #  can be indexed with keys
        data_dict = {}
        row_num = 0

        for row in reader:
            # Create tuple for row and assign to data_dict
            tuple_data = tuple([float(row[column]) for column in column_titles if row[column] != ''])
            
            if len(tuple_data) == len(column_titles):       # Account for missing data
                data_dict[row_num] = tuple_data
                row_num += 1


    return data_dict


def euclid_dist(point1: tuple, point2: tuple) -> float:
    """Compute the Eucledian distance between two points represented as tuples.
    Listing 7.1 in PPC, with modifications for compliance to PEP8

    Args:
        point1: A tuple representing a point in n-dimensional space.
        point2: A tuple representing a point in n-dimensional space.

    Returns:
        float: The Euclidean distance between the two points.

    Example:
        euclid_dist((1, 2.5), (2.1, 4)) should return 1.86 (approximately).
    """
    total = 0
    for i in range(len(point1)):
        diff = (point1[i] - point2[i])**2
        total += diff

    return m.sqrt(total)


def create_centroids(k: int, data: dict) -> list:

    """Create k centroids by picking random points from the data until 
    you have k unique centroids.

    Args:
        k: The number of centroids to create.
        data: A dictionary where each element corresponds to a data point, with keys
            corresponding to the row number and values as tuples of floats.

    Returns:
        list: a list of centroids, each centroid is a tuple of floats.
    """
    centroids = []
    count = 0
    centroid_keys = []

    while count < k:
        r_key = random.randint(1, len(data))
        if r_key not in centroid_keys:
            centroids.append(data[r_key])
            centroid_keys.append(r_key)
            count += 1

    return centroids


def mean(cluster):
    """Compute the mean of a list of points."""
    means = [0] * len(cluster[0])
    for point in cluster:
        for i, coord in enumerate(point):
            means[i] += coord
    return tuple(mean_coord / len(cluster) for mean_coord in means)


def create_clusters(k: int, centroids: list, data: dict, repeats=100) -> tuple:
    """Create clusters using the k-means algorithm
    From Listing 7.8, modified to comply with PEP8
    Args:
        k: how many clusters to create
        centroids: the list of centroids, one per cluster
        values: list of tuples
        repeats: how many iterations to run

    Returns:
        list, list: two lists are returned -- one is a list of clusters and the 
            second one is the list of centroids
    """
    # Modified function for extra credit
    while True:
        # Make copy to compare with after iteration
        prev_centroids = centroids[:]

        clusters = [[] for i in range(k)]       # Empty list of k clusters
        
        for key in data:
            # Compute distances between the point and each centroid, stored in a list
            distances = [euclid_dist(data[key], centr) for centr in centroids]
            min_dist = min(distances)
            min_index = distances.index(min_dist)       # Find index corresponding to closest centroid

            clusters[min_index].append(data[key])       # Append coordinate to approriate cluster
        

        for i in range(k):                              # Update centroids
            centroids[i] = mean(clusters[i])

        if prev_centroids == centroids:
            break

    return (clusters, centroids)


def visualize_clusters(dataset_name: str, titles: list, clusters: list,
                       centroids: list) -> plt.Figure:
    """OPTIONAL - Extra credit (up to 50xp)
    Visualize the clusters and centroids. Use a different color for each cluster. 
    Args: 
        dataset_name: The name of the dataset
        titles: list of string column titles
        clusters: list of lists of tuples
        centroids: list of tuples
    Returns:
        matplotlib.pyplot.Figure: The figure object
    """
    figure = plt.figure(figsize=(6,4))
    colors = ['r', 'g', 'b', 'y', 'c', 'm']
    color_ind = 0
    
    # Plot cluster data
    for cluster in clusters:
        cluster_x, cluster_y = zip(*cluster)

        plt.scatter(cluster_x, cluster_y, c=colors[color_ind])
        color_ind += 1

    # Plot centroids
    centroids_x, centroids_y = zip(*centroids)
    plt.scatter(centroids_x, centroids_y, marker='*', c='k')

    plt.title('{} clusters k = {}'.format(dataset_name, len(centroids)))
    plt.xlabel('{}'.format(titles[0]))
    plt.ylabel('{}'.format(titles[1]))
    plt.savefig(f'clusters_{dataset_name}_{'_'.join(titles)}.png')
    plt.show(block=False)


def main():
    """ Main driver for the program."""

    # Specifies the files and columns to analyze in the keys, and the number
    # of clusters in the values.
    datasets = {('earthquakes', ('latitude', 'longitude')): 5,
                ('earthquakes', ('depth', 'mag')): 5,
                ('cis210_scores', ('Projects', 'Exams')): 5}
    # Feel free to add more datasets or column pairs and experiment with different values of k

    # Compute clusters for all datasets
    for (dataset, titles), k in datasets.items():
        print(f'\nDataset: {dataset} {titles}')
        # Part 8.1
        data = load_numerical_data(dataset + '.csv', column_titles=titles)

        # Part 8.3
        centroids = create_centroids(k, data)
        print("Initialized the centroids.")

        # Parts 8.2 and 8.4 (create_clusters calls euclid_dist)
        clusters, centroids = create_clusters(k, centroids, data)
        print("\nCreated the clusters.")

        # Optional extra-credit 8.5
        visualize_clusters(dataset, titles, clusters, centroids)
        print("Visualized the clusters.")


if __name__ == '__main__':
    main()

