class Solution:
    def countWays(self, n: int) -> int:
        # code here
        
        i = n
        ans = 0
        
        dp = [-1] * (n+1)
        
        def fun(i):
            
            
            
            if (i == 0):
                return 1
            elif i <0:
                return 0
                
            if dp[i] != -1:
                return dp[i]
                
            ans1 = fun(i-1)
            ans2 = fun(i-2)
            
            dp[i] = ans1+ans2
            
            return dp[i]
            
            
        ans = fun (n)
        return ans

'''
Link: https://www.geeksforgeeks.org/problems/count-ways-to-reach-the-nth-stair-1587115620/1

There are n stairs, a person standing at the bottom wants to reach the top. The person can climb either 1 stair or 2 stairs at a time.

Count the number of ways, the person can reach the top (order does matter). 

Examples:

Input: n = 1
Output: 1
Explanation: There is only one way to climb 1 stair. 
Input: n = 3
Output: 3
Explanation: The following are three ways to reach the n-th stair.
 
Input: n = 4
Output: 5
Explanation: There are five ways to reach 4th stair: [1, 1, 1, 1], [1, 1, 2], [2, 1, 1], [1, 2, 1] and [2, 2].
Constraints:

1 ≤ n ≤ 40
Expected Complexities
Time Complexity: O(n)
Auxiliary Space: O(1)
'''