class Solution:
    def maxProduct(self, root):
        MOD = 10**9 + 7
        
        total_sum = self.getSum(root)
        
        self.max_product = 0
        
        self.dfs(root, total_sum)
        
        return self.max_product % MOD
    
    def getSum(self, node):
        if not node:
            return 0
        return node.val + self.getSum(node.left) + self.getSum(node.right)
    
    def dfs(self, node, total_sum):
        if not node:
            return 0
        
        left_sum = self.dfs(node.left, total_sum)
        right_sum = self.dfs(node.right, total_sum)
        current_sum = node.val + left_sum + right_sum
        
        product = current_sum * (total_sum - current_sum)
        self.max_product = max(self.max_product, product)
        
        return current_sum