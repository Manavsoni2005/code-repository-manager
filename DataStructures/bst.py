# for popular snippets
class BSTNode:
    def __init__(self,usage_count,snippet):
        self.usage_count=usage_count
        self.snippet=snippet
        self.left=None
        self.right=None
        
class PopularSnippetBST:
    def __init__(self):
        self.root=None
    
    def insert(self,usage_count,snippet):
        self.root=self._insert(self.root,usage_count,snippet)
        
    def _insert(self, node, usage_count, snippet):
        if not node:
            return BSTNode(usage_count, snippet)

        if usage_count < node.usage_count:
            node.left = self._insert(node.left, usage_count, snippet)
        else:
            node.right = self._insert(node.right, usage_count, snippet)

        return node
    
    
    def get_top_snippets(self, k=5):
        #Returns top k most-used snippets
        result = []
        self._reverse_inorder(self.root, result, k)
        return result
    

    def _reverse_inorder(self, node, result, k):
        if not node or len(result) >= k:
            return

        self._reverse_inorder(node.right, result, k)
        if len(result) < k:
            result.append((node.usage_count, node.snippet))
        self._reverse_inorder(node.left, result, k)

    
