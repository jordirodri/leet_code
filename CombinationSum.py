from typing import List

class Tree:
    def __init__(self):
        self.root = None

    def get_leafs(self):
        self.root.get_leafs()

    def get_branchs_list(self):
        self.root.get_branchs_list()

class TreeNode:

    def __init__(self, value):
        self.children = []
        self.parent = None
        self.value = value

    def add_child(self, treeNode):
        self.children.append(treeNode)
        treeNode.parent = self

    def is_root(self):
        return self.parent == None

    def is_leaf(self):
        return len(self.children) == 0

    def get_leafs(self):
        leaf_nodes = []
        if self.is_leaf():
            leaf_nodes.append(self)
        else:
            for item in self.children:
                leaf_nodes.append(*item.get_leafs())
        return leaf_nodes

    def calculate_branch_sum(self):
        sum = self.value
       # for child in self.children:
       #     sum += child.value

        if self.parent != None:
            sum += self.parent.calculate_branch_sum()
        return sum

    def add_values_to_all_leafs(self, candidates, max_value):
        is_child_added = False
        all_leafs = self.get_leafs()
        for item in all_leafs:
            for candidate in candidates:
                current_value = item.calculate_branch_sum()
                if current_value + candidate <= max_value:
                    self.add_child(TreeNode(candidate))
                    is_child_added = True
        return is_child_added

    def get_branch_value(self):
        if self.is_root():
            return self.value
        else:
            return [self.value, self.parent.get_branch_value()]

    def get_branchs_list(self):
        result = []
        for child in self.children:
            if child.is_leaf():
                result.append(child.get_branch_value())
        return result




class CombinationSum:

    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        tree = Tree()

        tree.root = TreeNode(0)
        result = True
        while result:
            result = tree.root.add_values_to_all_leafs(candidates, target)

        return tree


candidates1 = [2, 3, 6, 7]
target1 = 7
# Output: [[2, 2, 3], [7]]


candidates2 = [2, 3, 5]
target2 = 8
# Output: [[2, 2, 2, 2], [2, 3, 3], [3, 5]]

candidates3 = [2]
target4 = 1

candidates = candidates1;
target = target1;

combination_sum = CombinationSum()

tree = combination_sum.combinationSum(candidates, target)

result2 = tree.get_branchs_list()

print(result2)
#Output: []