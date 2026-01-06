#brain of the system connects everything model and DS
from DataStructures.AVL_treee import AVLTree
from DataStructures.trie import Trie
from DataStructures.bst import PopularSnippetBST
from DataStructures.Linked_list import VersionDoublyLinkedList
from DataStructures.Stack import stack
from DataStructures.queue import recentqueue
from DataStructures.graph import DependencyGraph
from models.snippet import Snippet
from storage import StorageManager

class CodeRepositoryManager:
    def __init__(self):
        self.snippets=AVLTree()
        self.trie=Trie()
        self.undo_stack=stack()
        self.redo_stack=stack()
        self.recent=recentqueue()
        self.dependency=DependencyGraph()
        self.popularity=PopularSnippetBST()
        
        self.version_map={}
        self.next_id=1
        
        self.storage=StorageManager()
        
    def add_snippet(self,name,code,tags=None):
        snippet=Snippet(self.next_id,code,name,tags)
        self.snippets.insert(snippet.snippet_id,snippet)#inserted snippet code in snippet
        
        self.trie.insert(name.lower())#inserted name in trie for fast searching and auto
        if tags:
            for tag in tags:
                cleaned_tag = tag.strip().lower()
                if cleaned_tag:  # Only insert non-empty tags
                    self.trie.insert(cleaned_tag)
        history=VersionDoublyLinkedList() #added different different version in LL
        history.add_version(code)
        self.version_map[snippet.snippet_id]=history
        
        self.undo_stack.push(("add",snippet))
        self.redo_stack.clear()
        
        self.next_id+=1
        
        return snippet
    
    def delete_snippet(self, snippet_id):
        """Delete a snippet if it's safe to do so"""
        # Check if snippet exists
        snippet = self.snippets.search(snippet_id)
        if not snippet:
            return False, "Snippet not found"
        
        # Check if it's safe to delete (no dependencies)
        if not self.can_delete(snippet_id):
            dependents = self.dependency.get_dependents(snippet_id)
            return False, f"Cannot delete: snippet is used by {dependents}"
        
        # Store for undo
        self.undo_stack.push(("delete", snippet))
        self.redo_stack.clear()
        
        # Remove from all data structures
        self.snippets.delete(snippet_id)
        
        # Remove from version map
        if snippet_id in self.version_map:
            del self.version_map[snippet_id]
        
        # Remove from dependency graph
        if snippet_id in self.dependency.graph:
            del self.dependency.graph[snippet_id]
        
        return True, "Snippet deleted successfully"
        
        
    def search_snippet(self,snippet_id):
        snippet=self.snippets.search(snippet_id)
        if snippet:
            snippet.increment_usage()
            self.recent.enqueue(snippet.name)
    
        return snippet
    
    def autocomplete(self, prefix):
        prefix_lower = prefix.lower()  # Convert search prefix to lowercase
        matching_words = self.trie.search_prefix(prefix_lower)
        
        if not matching_words:
            return []
        
        # Find snippets that match these words
        matching_snippets = []
        all_snippets = self.snippets.inorder()
        
        for snippet in all_snippets:
            snippet_name_lower = snippet.name.lower()
            # Check if snippet name matches
            if  snippet_name_lower in matching_words:
                if snippet not in matching_snippets:
                    matching_snippets.append(snippet)
                continue
            
            # Check if any tag matches
            for tag in snippet.tags:
                cleaned_tag = tag.strip().lower()
                if cleaned_tag in matching_words:
                    if snippet not in matching_snippets:
                        matching_snippets.append(snippet)
                    break
    
        return matching_snippets
                    
        
    def update_snippet(self, snippet_id, new_code):
        snippet = self.snippets.search(snippet_id)
        if not snippet:
            print("Snippet not found")
            return None
        
        old_code = snippet.code
        snippet.update_code(new_code)
        
        self.version_map[snippet_id].add_version(new_code)
        self.undo_stack.push(("update", snippet_id, old_code))
        self.redo_stack.clear()

        return snippet

    def add_dependency(self,from_id,to_id):
        self.dependency.add_dependency(from_id,to_id)
        
    def can_delete(self,snippet_id):
        return self.dependency.can_delete(snippet_id)
    
    def get_popular_snippets(self, k=5):
        # Rebuild popularity BST from current snippets
        self.popularity = PopularSnippetBST()
        for snippet in self.snippets.inorder():
            if snippet.usage_count > 0:  # Only include used snippets
                self.popularity.insert(snippet.usage_count, snippet)
        
        return self.popularity.get_top_snippets(k)
    
    def get_recent_snippet(self):
        return self.recent.get_recent()
    
    def undo(self):
        action = self.undo_stack.pop()
        
        if not action:
            print("Nothing to undo")
            return None
        
        if action[0] == "add":
            _, snippet = action
            self.snippets.delete(snippet.snippet_id)
            
            # Remove from version map
            if snippet.snippet_id in self.version_map:
                del self.version_map[snippet.snippet_id]
            
            # Remove from dependency graph
            if snippet.snippet_id in self.dependency.graph:
                del self.dependency.graph[snippet.snippet_id]
            
            self.redo_stack.push(action)
            print(f"Undone: Added snippet '{snippet.name}'")
            
        elif action[0] == "delete":
            _, snippet = action
            self.snippets.insert(snippet.snippet_id, snippet)
            
            # Restore version history
            if snippet.snippet_id not in self.version_map:
                history = VersionDoublyLinkedList()
                history.add_version(snippet.code)
                self.version_map[snippet.snippet_id] = history
            
            self.redo_stack.push(action)
            print(f"Undone: Deleted snippet '{snippet.name}'")
            
        elif action[0] == "update":
            _, snippet_id, old_code = action
            snippet = self.snippets.search(snippet_id)
            if snippet:
                snippet.update_code(old_code)
                self.version_map[snippet_id].undo()
                self.redo_stack.push(action)
                print(f"Undone: Update to snippet {snippet_id}")
            else:
                print("Snippet not found for undo")
                
    def redo(self):
        action = self.redo_stack.pop()
        if not action:
            print("Nothing to redo")
            return None

        if action[0] == "add":
            _, snippet = action
            self.snippets.insert(snippet.snippet_id, snippet)
            
            # Restore version history
            if snippet.snippet_id not in self.version_map:
                history = VersionDoublyLinkedList()
                history.add_version(snippet.code)
                self.version_map[snippet.snippet_id] = history
            
            self.undo_stack.push(action)
            print(f"Redone: Added snippet '{snippet.name}'")
            
        elif action[0] == "delete":
            _, snippet = action
            self.snippets.delete(snippet.snippet_id)
            
            # Remove from version map
            if snippet.snippet_id in self.version_map:
                del self.version_map[snippet.snippet_id]
            
            # Remove from dependency graph
            if snippet.snippet_id in self.dependency.graph:
                del self.dependency.graph[snippet.snippet_id]
            
            self.undo_stack.push(action)
            print(f"Redone: Deleted snippet '{snippet.name}'")
            
        elif action[0] == "update":
            _, snippet_id, old_code = action  # CHANGED: This is old_code from undo
            snippet = self.snippets.search(snippet_id)
            if snippet:
                current_code = snippet.code  # Store current code
                snippet.update_code(old_code)  # Apply the old code (redo undoes the undo)
                self.version_map[snippet_id].redo()
                self.undo_stack.push(("update", snippet_id, current_code))  # CHANGED
                print(f"Redone: Update to snippet {snippet_id}")
            else:
                print("Snippet not found for redo")
            
    def save_to_file(self):
        return self.storage.save_snippets(self)
    
    def load_from_file(self):
        self.snippets = AVLTree()
        self.trie = Trie()
        self.version_map = {}
        self.popularity = PopularSnippetBST()
        self.undo_stack.clear()
        self.redo_stack.clear()
        return self.storage.load_snippets(self)
    
    def clear_storage(self):
        return self.storage.clear_all_data()

    def reset_all(self):
        """Reset the entire system (clear memory and storage)"""
        # Clear memory
        self.snippets = AVLTree()
        self.trie = Trie()
        self.undo_stack.clear()
        self.redo_stack.clear()
        self.recent = recentqueue()
        self.dependency = DependencyGraph()
        self.popularity = PopularSnippetBST()
        self.version_map = {}
        self.next_id = 1
        
        # Clear storage file
        success, message = self.clear_storage()
        return success, message