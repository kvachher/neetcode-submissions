class Solution:
    def isPalindrome(self, s: str) -> bool:
        fixed = re.sub(r'[^a-zA-Z0-9]', '', s.strip().lower().replace(" ", ""))
        print(fixed)
        return fixed == fixed[::-1]