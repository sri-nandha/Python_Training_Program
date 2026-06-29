import math

class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
      
        left = 1
        right = max(piles)
        
        while left < right:
            mid_speed = left + (right - left) // 2
            
          
            total_hours = 0
            for pile in piles:
               
                total_hours += math.ceil(pile / mid_speed)
                
            
            if total_hours <= h:
                right = mid_speed
           
            else:
                left = mid_speed + 1
                
        return left
