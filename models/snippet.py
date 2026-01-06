from datetime import datetime

class Snippet:
    def __init__(self,snippet_id:int,code:str,name:str,tags: list =None):
        if not isinstance(snippet_id, int) or snippet_id < 1:
            raise ValueError("snippet_id must be a positive integer")
        if not name or not name.strip():
            raise ValueError("name cannot be empty")
        self.snippet_id=snippet_id#for avl
        self.code=code#for actual content
        self.name=name#for trie
        self.tags=[tag.strip() for tag in tags if tag.strip()] if tags else []#for filtering and searching
        self.created_at=datetime.now()
        self.updated_at=self.created_at#for history version
        self.usage_count=0#for most used
        
    def update_code(self, new_code: str):
        #Update snippet code and timestamp
        self.code = new_code
        self.updated_at = datetime.now()
        
    def __str__(self):
        return f"Snippet(id={self.snippet_id}, name='{self.name}', tags={self.tags})"

    def increment_usage(self):
        #Increase usage count when snippet is accessed
        self.usage_count += 1

    def __repr__(self):
        return self.__str__()
        

        