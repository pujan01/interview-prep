class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
      if not s: 
        return 0
      if len(s) == 1: return 1 
      l = 0
      res = 1
      window = set(s[0])
      for r in range(1, len(s)):
        if s[r] in window:
            while l < r and s[r] in window:
                window.remove(s[l])
                l += 1
        window.add(s[r])
        res = max(res, len(window))
      return res
        

        

            