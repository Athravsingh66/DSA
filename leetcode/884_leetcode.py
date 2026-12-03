# Question
# LeetCode 884 - Uncommon Words from Two Sentences



# Solution
class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        uncommon = []
        word1 = s1.split()
        word2 = s2.split()

        for i in range(len(word1)):
            if word1.count(word1[i]) == 1 and word2.count(word1[i]) == 0:
                uncommon.append(word1[i])

        for i in range(len(word2)):
            if word2.count(word2[i]) == 1 and word1.count(word2[i]) == 0:
                uncommon.append(word2[i])
        
        return uncommon
    