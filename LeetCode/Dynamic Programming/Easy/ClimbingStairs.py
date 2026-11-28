class Solution(object):
    def climbStairs(self, n):
        """
        :type n: int
        :rtype: int
        """

        dp = [-1]*(n+1)
        ans = 0

        def fun(n):

            if n == 0:
                return 1
            if n <0:
                return 0
            
            if dp[n] != -1:
                return dp[n]

            ans = fun(n-1) + fun(n-2)
            dp[n] = ans
            return dp[n]

        ans = fun(n)
        return ans


'''
https://leetcode.com/problems/climbing-stairs/description/

You are climbing a staircase. It takes n steps to reach the top.

Each time you can either climb 1 or 2 steps. In how many distinct ways can you climb to the top?

 

Example 1:

Input: n = 2
Output: 2
Explanation: There are two ways to climb to the top.
1. 1 step + 1 step
2. 2 steps
Example 2:

Input: n = 3
Output: 3
Explanation: There are three ways to climb to the top.
1. 1 step + 1 step + 1 step
2. 1 step + 2 steps
3. 2 steps + 1 step
 

Constraints:

1 <= n <= 45
'''