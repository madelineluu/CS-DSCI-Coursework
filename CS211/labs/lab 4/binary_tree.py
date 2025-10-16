"""
Binary Tree
"""

class Node():

    def __init__(self, node_data:int):
        self.node_data = node_data

    def sum_node_data(self):
        raise NotImplementedError("Not implemented for Node class")

    def __str__(self):
        return f'{self.node_data}'


class Leaf(Node):

    def __init__(self, node_data: int):
        self.node_data = node_data

    def sum_node_data(self):
        return self.node_data

    def __str__(self):
        return f'{self.node_data}'
    
    def height(self):
        return 0



class Internal(Node):

    def __init__(self, node_data: int, left: Node, right: Node):
        self.node_data = node_data
        self.left = left
        self.right = right

    def sum_node_data(self):
        assert isinstance(self.left, Node) and isinstance(self.right, Node)
        return self.node_data + self.left.sum_node_data() + self.right.sum_node_data()

    def __str__(self):
        return f'<{self.node_data}, {str(self.left)}, {str(self.right)}>'
    
    def height(self):
        self.height = max(self.left.height(), self.right.height())
        self.height += 1
        return self.height


def main():
    l1 = Leaf(3)
    l2 = Leaf(6)
    l3 = Leaf(9)
    i = Internal(7, l2, l3)
    root = Internal(5, l1, i)
    print(root.sum_node_data())
    print(root)
    print(root.height())

if __name__ == '__main__':
    main()