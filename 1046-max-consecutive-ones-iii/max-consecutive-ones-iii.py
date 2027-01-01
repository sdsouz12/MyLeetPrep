class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:

        left = 0
        bestCount = 0
        flips = 0


        for right in range(len(nums)):
            if nums[right] == 0:
                flips += 1
                while flips > k:
                    if nums[left] == 0:
                        
                        left = left +1
                        flips -= 1

                    else:
                        left +=1

            bestCount = max(bestCount, right-left +1)

        return bestCount

        
                #we need to move left right after the first flipped zero for this sequence


        
                   
            
            
            
            

                
                

                
        