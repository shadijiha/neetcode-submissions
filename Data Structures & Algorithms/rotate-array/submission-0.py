class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        k = k % len(nums)
        
        last_k_elements = nums[-k:]
        
        # move all elements to the right by k
        for i in reversed(range(len(nums))):
            nums[i] = nums[i - k]
        
        # place the last k elements in the beginning
        for i in range(k):
            nums[i] = last_k_elements[i]