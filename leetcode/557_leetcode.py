# Question
# LeetCode 557 - Reverse Words in a String III



# Solution
class Solution:
    def reverseWords(self, s: str) -> str:
        word = s.split()
        a = ""
        for i in word:
            a += i[::-1]
            a += " "    
            
        return a.rstrip()
    
    
# Another way to solve this Problem

class Solution:
    def reverseWords(self, s: str) -> str:
        words = s.split()
        return " ".join(word[::-1] for word in words)

