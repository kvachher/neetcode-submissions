class Solution:
    def isPalindrome(self, s: str) -> bool:
        fixed = s.strip().lower().replace(" ", "")
        fixed = re.sub(r'[^a-zA-Z0-9]', '', fixed)
        print(fixed)
        return fixed == fixed[::-1]