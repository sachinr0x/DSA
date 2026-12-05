class Solution:
    def fractionalKnapsack(self, val, wt, capacity):
        #code here
        
        hmap = {}
        res = 0
        arr = []

        for i in range(len(val)):
            arr.append([i, val[i] / wt[i]])
            
        arr.sort(key = lambda x:x[1], reverse = True)
            
        
        # for i in range(len(val)):
            
        #     hmap[i] = hmap.get(i, 0) + val[i]/wt[i]
            
        # while hmap and capacity:
        #     keyMax= max(hmap, key = hmap.get)
            
        #     if wt[keyMax] < capacity:
            
        #         res+= val[keyMax]
        #         capacity-= wt[keyMax]
        #         del hmap[keyMax]
        #     else:
        #         t = hmap.get(keyMax)
        #         r = t * capacity
        #         res+= r
        #         capacity = 0
        #         del hmap[keyMax]
        i = 0
        
        while arr and capacity:
            
            if wt[arr[i][0]] < capacity:
                res+= val[arr[i][0]]
                capacity -= wt[arr[i][0]]
                del arr[i]
                
            else:
                res+= arr[i][1] * capacity
                del arr[i]
                capacity = 0
                
        return res
            
"""
Link: https://www.geeksforgeeks.org/problems/fractional-knapsack-1587115620/1

Given two arrays, val[] and wt[] , representing the values and weights of items, and an integer capacity representing the maximum weight a knapsack can hold, determine the maximum total value that can be achieved by putting items in the knapsack. You are allowed to break items into fractions if necessary.
Return the maximum value as a double, rounded to 6 decimal places.

Examples :

Input: val[] = [60, 100, 120], wt[] = [10, 20, 30], capacity = 50
Output: 240.000000
Explanation: By taking items of weight 10 and 20 kg and 2/3 fraction of 30 kg. Hence total price will be 60+100+(2/3)(120) = 240
Input: val[] = [500], wt[] = [30], capacity = 10
Output: 166.670000
Explanation: Since the item’s weight exceeds capacity, we take a fraction 10/30 of it, yielding value 166.670000.
Constraints:

val.size() ≤ 105
1 ≤ val[i], wt[i] ≤ 104
1 ≤ capacity ≤ 109
wt.size() = val.size()
"""            
            
            
            
        
        
            