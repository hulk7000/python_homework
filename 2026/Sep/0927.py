l1 = [4, 3, 2]
l2 = [9, 6, 7]

def addtwonum(l1, l2):
    num1 = l1[::-1]
    num2 = l2[::-1]

    number1 = int("".join(map(str, num1)))
    number2 = int("".join(map(str, num2)))

    answer = number1 + number2

    return answer

#print(addtwonum(l1, l2))


s = "pwwkew"
def lengthOfLongestSubstring(s):
    letters = set()
    start = 0
    longest = 0

    for i in range(len(s)):
        while s[i] in letters:
            letters.remove(s[start])
            start += 1

        letters.add(s[i])

        current = i - start + 1

        if current > longest:
            longest = current

    return longest

#print(lengthOfLongestSubstring(s))


s = "PAYPALISHIRING"
def convert(s, numrows):
    if numrows == 1:
        return s
    rows = [""] * numrows
    row = 0
    direction = 1
    for char in s:
        rows[row] += char
        if row == 0:
            direction = 1
        elif row == numrows - 1:
            direction = -1
        row += direction
    return "".join(rows)
print(convert("uerfjesofjseifojs", 3))


class Solution:
    def reverse(self, x):
        if x < 0:
            i = -x
            stack = list(str(i))
            result = ""
            while stack:
                result += stack.pop()
            result = -int(result)
        else:
            i = x
            stack = list(str(i))
            result = ""
            while stack:
                result += stack.pop()
            result = int(result)
        if result > 2147483647 or result < -2147483648:
            return 0
        return result
print(Solution().reverse(-120))