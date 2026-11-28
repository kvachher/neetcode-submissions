class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        library = defaultdict(list)
        # 'xyz' : [word1, word2, ...]

        for s in strs:
            key = "".join(sorted(s))
            library[key].append(s)

        return list(library.values())