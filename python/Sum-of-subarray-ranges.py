# Problem: Sum of subarray ranges
# Difficulty: Medium
# Link: https://www.geeksforgeeks.org/problems/sum-of-subarray-ranges/1
# Time Complexity: O(n) (4 times) - O(n) solution
# Space Complexity: O(n) as we use stacks
# Approach: This is an advanced form of the contribution technique where we basically first use 
# stacks to calculate how many subarrays each element is min element of to its left and how many 
# in quantity is it the maximum element of. Then we can use form of contribution technique 
# where we see that we multiply how much each element contribution to maximum sum and how much to minimum subarray sums
# so how we are doing this is that instead of doing max-min for each subarray we take the max element of each subarray 
# and add it to the total max contribuiton and then min of each subrray and add it to total min contribution 
# therefore we see that contribution technique works where each element contributes its max*itself - min*itself. for example
# in [1,3,2] 1 is min for 2 subarray on its right [1,3] and [1,3,2] but its max for 0 
# so its contribution is (max-min)*1 which is (0-2)*1 = -2. Similarly we take contribution of each
# elements and we can find the total ranges in O(n) time
# For O(n^2) we can do nested loop find, the max and mn of each subarray and when we break out of the inner loop
# we take max-min difference and add it to the total.


class Solution:
    def subarrayRanges(self, arr: list[int]) -> int:
        # code here
        n = len(arr)
        leftMin = [0]*n
        rightMin = [0]*n
        leftMax = [0]*n
        rightMax = [0]*n
        stack = []
        for i in range(n):
            while stack and arr[stack[-1]] > arr[i]:
                stack.pop()
            leftMin[i] = i+1 if not stack else i-stack[-1]
            stack.append(i)
        stack = []
        for i in range(n-1,-1,-1):
            while stack and arr[stack[-1]]>=arr[i]:
                stack.pop()
            rightMin[i] = n-i if not stack else stack[-1]-i
            stack.append(i)
        stack = []
        for i in range(n):
            while stack and arr[stack[-1]] < arr[i]:
                stack.pop()
            leftMax[i] = i+1 if not stack else i-stack[-1]
            stack.append(i)
        stack = []
        for i in range(n-1,-1,-1):
            while stack and arr[stack[-1]]<=arr[i]:
                stack.pop()
            rightMax[i] = n-i if not stack else stack[-1]-i
            stack.append(i)
        total = 0
        for i in range(len(arr)):
            mx = leftMax[i] * rightMax[i]
            mn = leftMin[i] * rightMin[i]
            total += (mx-mn)*arr[i]
            #total max - total_min 
            # so this is type of contribution technique
        return total