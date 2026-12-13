class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, res = 0, 0

        freqMap = defaultdict(int)

        maxf = 0

        for r in range(len(s)):
            lChar = s[l]
            rChar = s[r]
            freqMap[rChar] = freqMap.get(rChar, 0) + 1
            
            maxf = max(maxf, freqMap[rChar])

            while (r - l + 1) - maxf > k:
                freqMap[lChar] -= 1
                l += 1

            res = max(res, r - l + 1)
        
        return res

