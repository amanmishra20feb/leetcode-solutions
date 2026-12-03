class Solution(object):
    def pivotArray(self, nums, pivot):
        smaller = []
        equal = []
        greater = []

        for curr in nums:
            if curr < pivot:
                smaller.append(curr)

            elif curr == pivot:
                equal.append(curr)

            else:
                greater.append(curr)
        return smaller + equal + greater

        