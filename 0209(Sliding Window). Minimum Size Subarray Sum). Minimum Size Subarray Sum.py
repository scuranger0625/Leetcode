# Leetcode, Ligmaball
class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        total = 0
        # 用來表示**正無限大**的語法。 意思是：將目前找到的最短長度初始化為無限大，因為我們還沒有找到任何可行解。
        min_len = float('inf')
        
        for right in range(len(nums)):
            # 將右指標所指向的元素加入目前視窗的總和
            total += nums[right]

            while total >= target:
                # 更新最短子陣列長度
                length = right - left + 1       # 視窗長度公式
                min_len = min(min_len, length)  # 更新目前視窗長度

                # 扣除最左側的元素
                total -= nums[left]
                # 移動左指標
                left += 1

        # 回傳答案
        if min_len ==float('inf'):
            return 0
        else:
            return min_len
