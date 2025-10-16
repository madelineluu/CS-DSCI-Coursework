"""
class designed to represent an image as a Quad Tree.

Madeline Luu
5/10/23
"""
from binary_matrix import *
from math import inf as infinity

class QuadTree:

    def __init__(self, depth=0, mean=None, size=None, nw=None, ne=None, se=None, sw=None) -> None:
        self.depth = depth
        self.mean = 0
        self.size = size if size is not None else (0,0)
        self.nw = nw
        self.ne = ne
        self.se = se
        self.sw = sw


    def insert(self, bin_mat, depth=0):
        self.depth = depth
        self.size = (len(bin_mat), len(bin_mat[0]))
        total = sum(sum(row) for row in bin_mat)
        self.mean = total / (self.size[0] * self.size[1])

        if all(bin_mat[i][j] == bin_mat[0][0] for i in range(self.size[0]) for j in range(self.size[1])):
            # Check that if all elements are the same, no need to split further
            return

        mid_row = self.size[0] // 2
        mid_col = self.size[1] // 2

        nw_mat = [row[:mid_col] for row in bin_mat[:mid_row]]
        ne_mat = [row[mid_col:] for row in bin_mat[:mid_row]]
        sw_mat = [row[:mid_col] for row in bin_mat[mid_row:]]
        se_mat = [row[mid_col:] for row in bin_mat[mid_row:]]

        self.nw = QuadTree()
        self.nw.insert(nw_mat, depth + 1)

        self.ne = QuadTree()
        self.ne.insert(ne_mat, depth + 1)

        self.sw = QuadTree()
        self.sw.insert(sw_mat, depth + 1)

        self.se = QuadTree()
        self.se.insert(se_mat, depth + 1)


    def reconstruct_image(self, depth):
        if self.nw is None or self.depth == depth:
            return [[1 if self.mean >= 0.5 else 0 for i in range(self.size[1])] for j in range(self.size[0])]
        
        mid_row = self.size[0] // 2
        mid_col = self.size[1] // 2
        
        nw_image = self.nw.reconstruct_image(depth)
        ne_image = self.ne.reconstruct_image(depth)
        sw_image = self.sw.reconstruct_image(depth)
        se_image = self.se.reconstruct_image(depth)
        
        top = [nw_image[i] + ne_image[i] for i in range(mid_row)]
        bottom = [sw_image[i] + se_image[i] for i in range(mid_row)]

        return top + bottom


    def __str__(self):
        result = []
        nodes = [(self, 0)]  # Stack to hold nodes and their depth

        while nodes:
            node, depth = nodes.pop()
            result.append("+" * depth + f"(({node.depth}, {node.mean:.1f}, {node.size}))")
            if node.se is not None:
                nodes.append((node.se, depth + 1))
            if node.sw is not None:
                nodes.append((node.sw, depth + 1))
            if node.ne is not None:
                nodes.append((node.ne, depth + 1))
            if node.nw is not None:
                nodes.append((node.nw, depth + 1))

        return "\n".join(result)

if __name__ == "__main__":
    binary_file = 'images/fisherman.txt'
    matrix = read_bin_matrix(binary_file)
    q_t = QuadTree()
    q_t.insert(matrix)
    # print(q_t)

    depth = infinity # why infinity?
    rec_mat = q_t.reconstruct_image(depth) 
    plot_bin_matrix(rec_mat)

    