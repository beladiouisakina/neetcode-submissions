class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams_group = defaultdict(list)    

        for s in strs:
            sortedS = ''.join(sorted(s))
            anagrams_group[sortedS].append(s)
        return list(anagrams_group.values())
        