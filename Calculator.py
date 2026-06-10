
class Solution:
    def tokenize(self, s):
        return (s.replace(' ', '')
                .replace('+', '|+|')
                .replace('-', '|-|')
                .replace('(', '|(|')
                .replace(')', '|)|')
                .split('|'))

    def calculate(self, s: str) -> int:
        return eval(s)

    def calculate_operation(self, s: str) -> int:
        try:
            return int(s)
        except:
            input = [item for item in self.tokenize(s) if item != '']
            result = 0
            sign_operation = 1
            stack = []
            for current_digit in input:
                if current_digit.isnumeric():
                    result += sign_operation * int(current_digit)
                    sign_operation = 1
                else:
                    if current_digit == '(':
                        stack.append(sign_operation)
                        stack.append(result)
                        result = 0
                        sign_operation = 1
                    if current_digit == ')':
                        previous_result = int(stack.pop())
                        previous_sign = int(stack.pop())
                        result = (result * previous_sign) + previous_result
                    if current_digit == '+':
                        sign_operation = 1
                    elif current_digit == '-':
                        sign_operation *= -1
            return result


input0 = "1 + 1"
input1 = " 2-1 + 2 "
input2 = "(1+(4+5+2)-3)+(6+8)"
input3 = "(1+(4+5)+(2+1)-3)+(6+8)"
input4 = "2147483647"
input5 = "1-(     -2)"
input6 = "-2+ 1"
input7 = "- (3 + (4 + 5))"
input8 = "2-4-(822222222+2-6+(8+4-(1)+8-10))"

inputValue = input7
result1 = Solution().calculate(input8)
result3 = Solution().calculate_operation(input8)

print(result1)
# print(result2)
print(result3)
