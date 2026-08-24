from typing import List


class Tree:
    def __init__(self):
        self.root = None

    def get_leafs(self):
        self.root.get_leafs()

    def get_branchs_list(self):
        self.root.get_branchs_list()

    def calculate_target_branches(self, child, target_value):
        result = []
        child.calculate_target_branches(result)

        sum_items = 0
        items_list = []
        final_result = []
        for item in result:
            if item:
                sum_items += item
                items_list.append(item)
                if sum_items == target_value:
                    items_list_sort = items_list.sort()
                    final_result.append(items_list)
                    items_list = []
                    sum_items = 0

        new_list = []
        for item in final_result:
            if item not in new_list:
                new_list.append(item)


        #new_list = [new_list.append(item) for item in final_result if item not in new_list]

        return new_list


class TreeNode:

    def __init__(self, value):
        self.children = []
        self.parent = None
        self.value = value
        self.target_branch = False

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
                leaf_nodes.append(item.get_leafs())
        return leaf_nodes

    def calculate_branch_sum(self):
        sum = self.value
        # for child in self.children:
        #     sum += child.value

        if self.parent != None:
            sum += self.parent.calculate_branch_sum()
        return sum

    def add_values_to_node(self, candidates, max_value):
        is_child_added = False
        # all_leafs = self.get_leafs()

        for candidate in candidates:
            branch_sum = self.calculate_branch_sum()
            self.target_branch = True if branch_sum == max_value else False
            print(f'branch sum: {branch_sum}') if branch_sum == max_value else False
            #print(f'branch sum: {branch_sum}')
            if branch_sum + candidate <= max_value:
                new_child = TreeNode(candidate)
                self.add_child(new_child)
                new_child.add_values_to_node(candidates, max_value)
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

    def calculate_target_branches(self, result):
        is_part_of_success_branch = False
        for child in self.children:
            if child.calculate_target_branches(result):
                result.append(self.value)
                is_part_of_success_branch = True
                print('here')

        if self.target_branch == True:
                    #and len(self.children)==0):
            result.append(self.value)
            return True
        else:
            return is_part_of_success_branch

    def print_all(self):
        if self.is_root():
            print(f"\nRoot Node: {self.value}")
        else:
            print(f"\ncurrent_node-> name: {self.value} | parent_node -> {self.parent.value} ")

        for child in self.children:
            child.print_all()

class Solution:

    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        tree = Tree()

        tree.root = TreeNode(0)

        tree.root.add_values_to_node(candidates, target)

        for child in tree.root.children:
            result = tree.calculate_target_branches(child, target)

        #tree.root.print_all()
        return result


# https://leetcode.com/problems/combination-sum/description/

candidates1 = [2, 3, 6, 7]
target1 = 7
# Output: [[2, 2, 3], [7]]


candidates2 = [2, 3, 5]
target2 = 8
# Output: [[2, 2, 2, 2], [2, 3, 3], [3, 5]]

candidates3 = [2]
target3 = 1


candidates4 = [7,3,2]
target4 = 18

candidates = candidates4;
target = target4;
expected4 = [[7,7,2,2],[7,3,3,3,2],[7,3,2,2,2,2],[3,3,3,3,3,3],[3,3,3,3,2,2,2],[3,3,2,2,2,2,2,2],[2,2,2,2,2,2,2,2,2]]

result = Solution().combinationSum(candidates, target)


print(result)
# Output: []
