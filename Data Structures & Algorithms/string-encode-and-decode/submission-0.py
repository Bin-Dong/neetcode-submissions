import hashlib

class Solution:
    hashmap = {}
    def encode(self, strs: List[str]) -> str:
        encoded = repr(strs)
        self.hashmap[encoded] = strs
        return encoded

    def decode(self, s: str) -> List[str]:
        return self.hashmap[s]
