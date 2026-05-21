class Solution:
    def reverse(self, x: int) -> int:
        #Handling negative numbers
        sign = -1 if x<0 else 1
        x_str = str(abs(x))      #Convert to string
        x_rev = int(x_str[::-1])  #Reverse string
        result = sign*x_rev

        #Handle 32-bit overflow constraint
        if result < -2**31 or result > 2**31 - 1:
            return 0
        return result
