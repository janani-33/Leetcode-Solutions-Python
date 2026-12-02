class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        res_list=list()
        for i in range(1,n+1):
            if i%3==0 and i%5==0:
                res_list.append("FizzBuzz")
            elif i%3==0:
                res_list.append("Fizz")
            elif i%5==0:
                res_list.append("Buzz")
            else:
                res_list.append(str(i))
        return res_list
        