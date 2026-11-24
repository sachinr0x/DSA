class Solution(object):
    def rob(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        i = 0
        
        n = len(nums)
        j=0
        free = 1

        dp = []

        for j in range(n):
            dp.append([])
            k=0
            for k in range (2):
                dp[j].append(-1)


        def fun(i, n,free, dp, nums ):

            if i == n:
                return 0

            if dp[i][free] != -1:
                return dp[i][free]

            if free == 0:
                return fun(i+1, n, 1, dp, nums)

            c1 = nums[i] + fun(i+1, n, 0, dp, nums)
            c2 = fun(i+1, n, 1, dp, nums)

            ans = max(c2, c1)
            dp[i][free] = ans

            return ans

        ans = fun(i, n, free, dp, nums)
        return ans

'''
Link: https://leetcode.com/problems/house-robber/description/

You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed, the only constraint stopping you from robbing each of them is that adjacent houses have security systems connected and it will automatically contact the police if two adjacent houses were broken into on the same night.

Given an integer array nums representing the amount of money of each house, return the maximum amount of money you can rob tonight without alerting the police.

 

Example 1:

Input: nums = [1,2,3,1]
Output: 4
Explanation: Rob house 1 (money = 1) and then rob house 3 (money = 3).
Total amount you can rob = 1 + 3 = 4.
Example 2:

Input: nums = [2,7,9,3,1]
Output: 12
Explanation: Rob house 1 (money = 2), rob house 3 (money = 9) and rob house 5 (money = 1).
Total amount you can rob = 2 + 9 + 1 = 12.
 

Constraints:

1 <= nums.length <= 100
0 <= nums[i] <= 400
'''