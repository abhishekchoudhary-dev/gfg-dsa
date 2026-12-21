# Problem: Minimize the heights
# Difficulty: Medium
# Link: https://www.geeksforgeeks.org/problems/minimize-the-heights/1
# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach: this is a tricky greedy problem. We sort the array and then we take the first element and last element as the min and max of the range.
# Then we run a loop from 0 to n-1 and we check if the current element can be increased or decreased by k and still be within the range of the min and max.
# for all elements <=k we cannot decrement and we find a split point. the moment the element is >k we can reduce it and we calculate our low point taking lowest element + k
# as the array is sorted and the current element +k and high point taking the highest element - k.

class Solution:
    def getMinDiff(self, arr: list[int], k: int) -> int:
        # code here
        arr.sort()
        #lets run 2 loops
        ans = arr[-1]-arr[0] # as range same if all +k or -k
        for i in range(len(arr)-1):
            if arr[i+1]-k<0:
                continue
            low = min(arr[0]+k,arr[i+1]-k)
            high = max(arr[i]+k,arr[-1]-k)
            ans = min(ans,high-low)
        return ans