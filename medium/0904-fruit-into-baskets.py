# 904. Fruit Into Baskets
# Difficulty: Medium
# https://leetcode.com/problems/fruit-into-baskets/
# Runtime: 249 ms | Memory: 17 MB

class Solution(object):
    def totalFruit(self, fruits):
        basket= defaultdict(int)
        l=0
        best=0

        for r, f in enumerate(fruits):
            basket[f]+=1


            while len(basket)>2:

                left_f=fruits[l]
                basket[left_f]-=1

                if basket[left_f]==0:
                    del basket[left_f]
                
                l+=1
            
            best= max(best, r-l+1)
        
        return best
