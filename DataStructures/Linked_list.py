# for version connects 

from datetime import datetime
class VersionNode:
    def __init__(self, code):
        self.code = code
        self.timestamp = datetime.now()
        self.next = None
        self.prev=None

class VersionDoublyLinkedList:
    def __init__(self):
        self.head=None
        self.tail=None
        self.current=None 
        self.size=0
        
    def add_version(self,code):
        new_node=VersionNode(code)
        
        if self.head is None:
            self.head=self.tail=self.current=new_node
            self.size=1
        else:
            if self.current!=self.tail:
                node = self.current.next
                while node:
                    self.size -= 1
                    node = node.next
                self.current.next=None
                self.tail=self.current
                
            self.tail.next=new_node
            new_node.prev=self.tail
            self.tail=new_node
            self.current=new_node
            self.size+=1
        
    def undo(self):
        if self.current and self.current.prev:
            self.current = self.current.prev
            return self.current.code
        return None

    def redo(self):
        if self.current and self.current.next:
            self.current = self.current.next
            return self.current.code
        return None

    def get_current_version(self):
        if self.current:
            return self.current.code
        return None
        