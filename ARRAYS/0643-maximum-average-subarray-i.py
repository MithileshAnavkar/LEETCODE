class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        sum = 0
        for i in range(k):
            sum += nums[i]
        maxavg = sum/k
        for i in range(k,len(nums)):
            sum = sum - nums[i-k] + nums[i]  #sliding window
            avg = sum / k
            maxavg = max(avg,maxavg)
        return maxavg   