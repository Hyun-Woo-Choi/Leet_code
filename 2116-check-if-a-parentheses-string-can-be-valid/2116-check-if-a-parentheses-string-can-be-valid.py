"""
    Intuition: if valid Parentheses return True else False

    How to determine Validation:
        from stack
        if encounter ), 
            pop stack 
            
            if no stack check for locked index is 0
                add (
            if not 0, return False
"""

class Solution:
    def canBeValid(self, s: str, locked: str) -> bool:
        n = len(s)

        if n % 2 == 1:
            return False
        
        open_balance = 0
        for i in range(n):
            if s[i] == '(' or locked[i] == '0':
                open_balance += 1
            else:
                open_balance -= 1
            
            if open_balance < 0:
                return False
        close_balance = 0

        for i in range(n -1, -1, -1):
            if s[i] == ')' or locked[i] == '0':
                close_balance += 1
            else:
                close_balance -= 1

            if close_balance < 0:
                return False
        
        return True