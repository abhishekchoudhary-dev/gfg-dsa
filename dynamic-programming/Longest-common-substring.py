# Problem: Longest common substring
# Difficulty: Medium
# Link: https://www.geeksforgeeks.org/problems/longest-common-substring/1
# Time Complexity: O(n*m)
# Space Complexity: O(1)
# Approach: This is a typical dynamic programming problem but since this is about a substring and not about a subseuqnce
# we only extend the diagonal in the dp grid where only dp[i-1][j-1] is incremented
# otherwise we just carry on as taking the eleement on the left or the top will not give us a continous substring 
# but a subsequence which is not what we want

class Solution:
    def longCommSubstr(self, s1: str, s2: str) -> int:
        # code here
        mx = 0
        run = 0
        #d = {char:idx for idx,char in enumerate(s2)}
        if s1=="" or s2=="":
            return 0
        
        dp = [[0]*len(s1) for _ in range(len(s2))]
        for i in range(len(s1)):
            if s2[0]==s1[i]:
                dp[0][i]=1
                mx=1
        for i in range(len(s2)):
            if s1[0]==s2[i]:
                dp[i][0]=1
                mx=1
        for i in range(1,len(dp)):
            for j in range(1,len(dp[0])):
                if s1[j] == s2[i]:
                    dp[i][j] = dp[i-1][j-1]+1
                    #to extend a continous substring
                    # we have to extend the diagonal
                    # when we take extension with dp[i-1][j]
                    # and with dp[i][j-1] is for non-contiguous values
                    mx = max(mx,dp[i][j])
        return mx