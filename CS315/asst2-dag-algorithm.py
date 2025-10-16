import sys
from collections import defaultdict

"""
For this assignment, you are to write a program which will take the description 
of an unweighted directed acyclic graph and output the following measures:

 1. the total number of distinct paths (of all lengths) from 1 to n
 2. the length of the longest path from 1 to n
 3. the number of distinct longest paths from 1 to n of the length above

    input:
    * You may pass in the name of the file containing the graph as an 
    argument to your program. *

    output:
    Total number of paths: 8
    Longest path length: 4
    Number of long paths: 1
"""

def analyze_dag(filename):

    # Open and read input file 
    with open(filename, 'r') as f:
        lines = f.read().splitlines()
    
    n = int(lines[0])  # number of nodes
    m = int(lines[1])  # number of edges
    edges = [tuple(map(int, line.split())) for line in lines[2:]]

    # Build the adjacency list
    adj = defaultdict(list)
    for u, v in edges:
        adj[u].append(v)
    
    # Initialize arrays
    num_paths = [0] * (n + 1)
    longest_path = [0] * (n + 1)
    count_longest_paths = [0] * (n + 1)

    # Start node is 1
    num_paths[1] = 1
    count_longest_paths[1] = 1

    # Topological order is guaranteed: 1 to n
    for u in range(1, n + 1):
        for v in adj[u]:
            # Count total paths
            num_paths[v] += num_paths[u]

            # Update longest path
            if longest_path[u] + 1 > longest_path[v]:
                longest_path[v] = longest_path[u] + 1
                count_longest_paths[v] = count_longest_paths[u]
            elif longest_path[u] + 1 == longest_path[v]:
                count_longest_paths[v] += count_longest_paths[u]

    print(f"Total number of paths: {num_paths[n]}")
    print(f"Longest path length: {longest_path[n]}")
    print(f"Number of long paths: {count_longest_paths[n]}")

if __name__ == '__main__':
    # Ensure correct usage, file path input as arg
    if len(sys.argv) != 2:
        print("Usage: python dag_analysis.py <inputfile>")
    else:
        analyze_dag(sys.argv[1])
