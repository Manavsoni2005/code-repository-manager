# for recent snippets
class recentqueue:
    def __init__(self,capacity=10):
        self.capacity=capacity
        self.queue=[]
        
    def enqueue(self,item):
        if item in self.queue:
            self.queue.remove(item)
            
            
        if len(self.queue)>= self.capacity:
            self.queue.pop(0)
            
        self.queue.append(item)
        
    def get_recent(self):
        return list(reversed(self.queue))
    
    def is_empty(self):
        return len(self.queue)==0
    
    def size(self):
        return len(self.queue)
