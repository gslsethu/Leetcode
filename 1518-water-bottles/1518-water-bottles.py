class Solution:
    def numWaterBottles(self, numBottles: int, numExchange: int) -> int:
        c=numBottles  
        empty=numBottles  
        while empty>=numExchange:
            returns=empty//numExchange
            remainder=empty%numExchange
            c+=returns
            empty=returns+remainder

        return c


        