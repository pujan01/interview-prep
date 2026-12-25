class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = maxF = l = 0 
        mp = {}
        for r, c in enumerate(s):
            mp[c] = mp.get(c, 0) + 1
            maxF = max(maxF, mp[c])
            while (r - l + 1) - maxF > k:
                mp[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        return res