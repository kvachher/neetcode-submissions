class Solution:

    def encode(self, strs: List[str]) -> str:
        # each word wrapped in **
        encoded = ''
        for s in strs:
            encoded += (str(len(s)) + '#' + s)
        print(encoded)
        return encoded


    def decode(self, s: str) -> List[str]:
        i = 0
        res = []
        while i < len(s) : 
            if s[i] in '0123456789' :
                str_len = s[i]
                j = i+1
                while j < len(s) and s[j] != '#' :
                    str_len += s[j]
                    j += 1
                i = j
                word_length = int(str_len)
                res.append(s[i+1: i + word_length + 1])
                i += word_length
                word_legnth = 0
            i += 1
        return res

