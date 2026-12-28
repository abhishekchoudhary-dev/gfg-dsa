# Problem: Lexicographically largest bitonic sequence
# Difficulty: Medium
# Link: https://www.geeksforgeeks.org/problems/lexicographically-largesst-bitonic-sequence/1
# Time Complexity: O(n) 
# Space Complexity: O(n)
# Approach - We basically see that if its possible to find an answer which is after the initial return conditions is satisfied
# we just start with [r-1,r] as that would have the increasing part and also ensure largest lexicographic order
# then we keep adding decreasing number till the end till we hit l value. if our ans is still smaller than n
# then we add decreasing values on the left to keep it still lexicographically bigger which is why we use a deque
# then we are able to easily find the leargest bitonic sequence.

from collections import deque
class Solution:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:
        # code here
        if (r-l+1)<2 or (r-l+1)<n//2+1:
            return [-1]
        
        #if possible find starting point
        ans = deque([r-1,r]) #start
        candidate = r-1
        while len(ans)<n and candidate>=l:
            ans.append(candidate)
            candidate-=1
        
        # we might not hit n but might fill right part
        cand = r-2
        while len(ans)<n and cand>=l: # only runs if first didnt work
            ans.appendleft(cand)
            cand-=1
        
        return ans