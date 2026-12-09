# Leetcode, Ligmaball
class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        left= max(weights)   # 搜尋下界：至少能承載最重的單一包裹
        right= sum(weights)  # 搜尋上界：能在一天內運完所有包裹

        # 當搜尋空間仍存在多個候選解時，繼續搜尋
        while left < right:
            mid = (left+right)//2 # 選取本輪欲測試的候選承重

            # 初始化本輪運輸模擬
            total = 0  # 當天累計載重
            day = 1    # 目前使用的運輸天數

            # Greedy：每天盡可能裝載包裹
            for w in weights:
                if total + w <= mid:
                    total+=w
                else:
                    total= w
                    day+=1

            # 判斷承重是否滿足時間限制
            if day > days:
                left = mid+1
            else:
                right = mid
        # 回傳最小可行承重
        return left
