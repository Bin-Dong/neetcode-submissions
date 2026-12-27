class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # key = sorted 
        # value = nonsorted Anagram
        output = {}

        for n in strs:
            s = "".join(sorted(n))
            output[s] = (output.get(s, [])) + [n]

        return list(output.values())

    
        