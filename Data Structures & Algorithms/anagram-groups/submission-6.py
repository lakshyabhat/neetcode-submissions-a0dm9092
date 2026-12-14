class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        
        for word in strs:
            c = [0]*26
            for l in word:
                c[ord(l) - ord('a')] += 1
            res[tuple(c)].append(word)
        return list(res.values())