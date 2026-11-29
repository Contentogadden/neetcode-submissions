class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        meta = {}
        for i in range(len(strs)):
            if ''.join(sorted(strs[i])) not in meta:
                meta[''.join(sorted(strs[i]))] = [strs[i]]
            else:
                meta[''.join(sorted(strs[i]))].append(strs[i])
        return list(meta.values())



