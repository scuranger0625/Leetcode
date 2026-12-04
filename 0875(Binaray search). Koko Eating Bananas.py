# Leetcode, Ligmaball
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)

        while left < right:
            total = 0 # 初始化累加變數  total:以該速率完成所有任務所需的時間
            mid = (left + right) // 2
            # 計算總處理時間
            for p in piles:
                a = p/mid
                b = math.ceil(a)
                total +=b

            # 判斷是否超時
            if total>h:
                # 更新 left
                left= mid+1
            else:
                # 更新 right
                right= mid

        return left         
        
