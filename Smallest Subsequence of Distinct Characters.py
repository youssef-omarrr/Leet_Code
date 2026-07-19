class Solution:
    def smallestSubsequence(self, s: str) -> str:
        # Count how many times each character still appears.
        count = {c: s.count(c) for c in s} 
        
        # Stack to build the answer.
        stack = []
        
        # Characters currently in the stack.
        seen = set()
        
        for c in s:
            # We've now processed one occurrence of c.
            count[c] -= 1
            
            # If c is already in the answer, skip it.
            if c in seen:
                continue
            
            # Remove larger characters from the "end" of the stack if they "appear again" later.
            while(
                stack # stack not empty
                and c < stack[-1] # the current char is less than the last added char in the stack
                and count[stack[-1]] > 0 # and that last added char is seen again later 
            ):
                seen.remove(stack.pop())
            
            # Add the current character.
            stack.append(c)
            seen.add(c)
        
        ans = "".join(stack)
        return ans

sol = Solution()
ans = sol.smallestSubsequence('cbacdcbc')
print (ans)