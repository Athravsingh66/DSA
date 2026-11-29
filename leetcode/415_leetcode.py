# Question
# LeetCode 415 - Add Strings



# Solution
class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        i = len(num1)-1
        j = len(num2)-1
        carry = 0
        result = []

        while i >= 0 or j >= 0 or carry:
            if i >= 0:
                x = ord(num1[i]) - ord("0")
            else:
                x = 0
            
            if j >= 0:
                y = ord(num2[j]) - ord("0")
            else:
                y = 0

            total = x + y + carry
            
            result.append(str(total % 10))
            carry = total // 10
            
            i -= 1
            j -= 1
            
        return "".join(result[::-1])


# Example to run in VS Code 

# obj = Solution()
# print(obj.addStrings("11","123"))   