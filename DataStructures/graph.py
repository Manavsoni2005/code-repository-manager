# for dependecy tracking
class DependencyGraph:
    def __init__(self):
        self.graph={}
    
    def add_snippet(self,snippet_id):
        if snippet_id not in self.graph:
            self.graph[snippet_id]=set()
            
    def add_dependency(self,from_snippet,to_snippet):
        self.add_snippet(from_snippet)
        self.add_snippet(to_snippet)
        self.graph[from_snippet].add(to_snippet)

    def get_dependencies(self, snippet_id):
        return self.graph.get(snippet_id, set())

    def get_dependents(self, snippet_id):
        dependents = set()
        for src, deps in self.graph.items():
            if snippet_id in deps:
                dependents.add(src)
        return dependents

    def can_delete(self, snippet_id):
        return len(self.get_dependents(snippet_id)) == 0