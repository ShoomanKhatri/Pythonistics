def isPalindrome(self, x: int) -> bool:
        if x<0:
            return False

        original = x
        result =0
        while x:
            digit = x%10
            result = result*10+digit

            x//=10
        
        return original == result