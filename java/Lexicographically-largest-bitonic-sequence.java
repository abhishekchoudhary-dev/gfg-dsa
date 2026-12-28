/* 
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
*/
import java.util.*;

class Solution {
    public int[] bitonicArray(int n, int l, int r) {
        // code here
        if ((r-l+1)<2 || r-l+1 < n/2+1){
            return new int[]{-1};
        }
        
        Deque<Integer> dq = new ArrayDeque<>();
        dq.addLast(r-1);
        dq.addLast(r);
        int candidate = r-1;
        while (dq.size()<n && candidate >= l){
            dq.addLast(candidate);
            candidate--;
        }
        int cand = r-2;
        while (dq.size()<n && cand >=l){
            dq.addFirst(cand);
            cand--;
        }
        int[] ans = new int[dq.size()];
        for(int i=0;i<ans.length;i++){
            ans[i] = dq.pollFirst();
        }
        return ans;
    }
}