#snippet storage
class AVLNode:
    def __init__(self,key,value):
        self.key=key#snippet id or name
        self.value=value#snippet object
        self.left=None
        self.right=None
        self.height=1
         
class AVLTree:
    def __init__(self):
        self.root=None
        
    def get_height(self,node):
        if node is None:
            return 0
        else:
            return node.height
        
    def balance(self,node):
        if node is None:
            return 0
        else:
            return (self.get_height(node.left) - self.get_height(node.right))
        
    def update_height(self,node):
        node.height = 1+max(self.get_height(node.left),self.get_height(node.right))
        
    def right_rotate(self,x):
        y=x.left
        alpha=y.right
        
        y.right=x
        x.left=alpha
        
        self.update_height(x)
        self.update_height(y)

        return y
    
    def left_rotate(self,x):
        y=x.right
        alpha=y.left
        
        y.left=x
        x.right=alpha
        
        self.update_height(x)
        self.update_height(y)

        return y
    
    def insert(self, key, value):#this is for user
        self.root = self._insert(self.root, key, value)
    
    def _insert(self,node,key,value):#this is internal logic
        if not node:
            return AVLNode(key, value)
        
        if key < node.key:
            node.left = self._insert(node.left, key, value)
        elif key > node.key:
            node.right = self._insert(node.right, key, value)
        else:
            node.value = value
            return node
            

        self.update_height(node)
        balance = self.balance(node)
        
        # LL
        if balance > 1 and key < node.left.key:
            return self.right_rotate(node)
        # RR
        if balance < -1 and key > node.right.key:
            return self.left_rotate(node)
        # LR
        if balance > 1 and key > node.left.key:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)
        # RL
        if balance < -1 and key < node.right.key:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node
    
    def delete(self,key):#this is for user
        self.root=self._delete(self.root,key)
        
    def _delete(self,node,key):#this is internal logic
        if not node:
            return node
        
        if key<node.key:
            node.left=self._delete(node.left,key)
        elif key>node.key:
            node.right=self._delete(node.right,key)
            
        else:
            if not node.left:
                return node.right
            elif not node.right:
                return node.left
            
            temp=self.min_value_node(node.right)
            node.key=temp.key
            node.value=temp.value
            node.right=self._delete(node.right,temp.key)
            
        if not node:
            return None
        
        self.update_height(node)
        balance=self.balance(node)
        
        if balance > 1 and self.balance(node.left) >= 0:
            return self.right_rotate(node)
        
        # Left Right
        if balance > 1 and self.balance(node.left) < 0:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)
        
        # Right Right
        if balance < -1 and self.balance(node.right) <= 0:
            return self.left_rotate(node)
        
        # Right Left
        if balance < -1 and self.balance(node.right) > 0:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)
        
        return node
            
    def min_value_node(self,node):
        current=node
        while current.left:
            current=current.left
        return current
            
    
    def search(self, key):#this is for user
        return self._search(self.root, key)

    def _search(self, node, key):#this is internal logic
        if not node:
            return None
        if key == node.key:
            return node.value
        if key < node.key:
            return self._search(node.left, key)
        else:
            return self._search(node.right, key)
    
    def inorder(self):#this is for user
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):#this is internal logic
        if node:
            self._inorder(node.left, result)
            result.append(node.value)
            self._inorder(node.right, result)        