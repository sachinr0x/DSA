import sys
class Solution:
    def findMin(self, n: int) -> int:

        
        #using recursion
        # ans = [sys.maxsize]
        
        # coins = [10, 5, 2, 1]
        # idx = 0
        
        # sum = 0
        # temp = 0
        
        
        # def fun( temp, idx, coins, n, sum ):
            
        #     if (sum == n):
        #         if ans[0] > temp:
        #             ans[0] = temp
        #         return
        #     if (idx == 4):
        #         return
            
        #     fun(temp, idx+1, coins, n, sum)
            
        #     if (sum+ coins[idx] <= n):
        #         sum+=coins[idx]
        #         temp+=1
        #         fun( temp, idx, coins, n, sum)
        #         temp-=1
        #         sum-=coins[idx]
            
        # fun(temp, idx, coins, n, sum)
        # return ans[0]
        
        coins = [10, 5, 2, 1]
        
        ans = sys.maxsize
        ans = 0
        check = n
        
        for i in range(len(coins)):
            if (check >= coins[i]):
                x = check // coins[i]
                check = check-(x*coins[i])
                ans+=x
        return ans


'''
Link: https://www.geeksforgeeks.org/problems/-minimum-number-of-coins4426/1

Given an integer n representing a target value and an infinite supply of coins of denominations 1, 2, 5, and 10, find the minimum number of coins required to make the value n.

Examples:

Input: n = 39
Output: 6
Explanation: 39 can be formed using 3 coins of 10 rupees, 1 coin of 5 rupees and 2 coins of 2 rupees so minimum coins required are 6.
Input: n = 121
Output: 13
Explanation: 121 can be formed using 12 coins of 10 rupees and 1 coin of 1 rupees.
Constraints:

1 ≤ n ≤ 106
Expected Complexities
Time Complexity: O(n)
Auxiliary Space: O(1)
'''