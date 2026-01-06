import json
import os
from datetime import datetime

class StorageManager:
    def __init__(self, filename="snippets_data.json"):
        self.filename = filename

    def save_snippets(self, manager):
        data = self._initialize_save_data(manager)

        for snippet in manager.snippets.inorder():
            self._save_snippet(snippet, manager, data)

        self._save_dependencies(manager, data)

        return self._write_to_file(data)

    def _initialize_save_data(self, manager):
        return {
            "next_id": manager.next_id,
            "snippets": [],
            "dependencies": {},
            "version_history": {}
        }

    def _save_snippet(self, snippet, manager, data):
        data["snippets"].append(self._snippet_to_dict(snippet))
        self._save_version_history(snippet, manager, data)

    def _snippet_to_dict(self, snippet):
        return {
            "snippet_id": snippet.snippet_id,
            "name": snippet.name,
            "code": snippet.code,
            "tags": snippet.tags,
            "created_at": snippet.created_at.isoformat(),
            "updated_at": snippet.updated_at.isoformat(),
            "usage_count": snippet.usage_count
        }

    def _save_version_history(self, snippet, manager, data):
        if snippet.snippet_id not in manager.version_map:
            return

        versions = []
        current = manager.version_map[snippet.snippet_id].head

        while current:
            versions.append({
                "code": current.code,
                "timestamp": current.timestamp.isoformat()
            })
            current = current.next

        data["version_history"][str(snippet.snippet_id)] = versions

    def _save_dependencies(self, manager, data):
        for sid, deps in manager.dependency.graph.items():
            data["dependencies"][str(sid)] = list(deps)

    def _write_to_file(self, data):
        try:
            with open(self.filename, "w") as f:
                json.dump(data, f, indent=4)
            return True, f"Data saved to {self.filename}"
        except Exception as e:
            return False, f"Error saving data: {str(e)}"

    def load_snippets(self, manager):
        if not os.path.exists(self.filename):
            return False, f"No save file found: {self.filename}"

        try:
            with open(self.filename, "r") as f:
                data = json.load(f)

            manager.next_id = data.get("next_id", 1)

            self._load_snippets(data, manager)
            self._load_dependencies(data, manager)

            return True, f"Loaded {len(data.get('snippets', []))} snippets from {self.filename}"

        except Exception as e:
            return False, f"Error loading data: {str(e)}"

    def _load_snippets(self, data, manager):
        from models.snippet import Snippet
        from DataStructures.Linked_list import VersionDoublyLinkedList

        for item in data.get("snippets", []):
            snippet = Snippet(
                item["snippet_id"],
                item["code"],
                item["name"],
                item["tags"]
            )

            snippet.created_at = datetime.fromisoformat(item["created_at"])
            snippet.updated_at = datetime.fromisoformat(item["updated_at"])
            snippet.usage_count = item["usage_count"]

            manager.snippets.insert(snippet.snippet_id, snippet)
            self._insert_into_trie(snippet, manager)
            self._restore_versions(snippet, data, manager, VersionDoublyLinkedList)
            manager.popularity.insert(snippet.usage_count, snippet)

    def _insert_into_trie(self, snippet, manager):
        manager.trie.insert(snippet.name.lower())  # Store in lowercase
        for tag in snippet.tags:
            cleaned_tag = tag.strip().lower()
            if cleaned_tag:  # Only insert non-empty tags
                manager.trie.insert(cleaned_tag)
    
    
    def _restore_versions(self, snippet, data, manager, VersionList):
        version_list = VersionList()
        versions = data.get("version_history", {}).get(str(snippet.snippet_id), [])

        for v in versions:
            version_list.add_version(v["code"])

        manager.version_map[snippet.snippet_id] = version_list

    def _load_dependencies(self, data, manager):
        for sid, deps in data.get("dependencies", {}).items():
            sid = int(sid)
            manager.dependency.add_snippet(sid)
            for dep in deps:
                manager.dependency.add_dependency(sid, dep)

    def clear_all_data(self):
        """Delete the storage file and clear all saved data"""
        try:
            if os.path.exists(self.filename):
                os.remove(self.filename)
                return True, f"All data deleted from {self.filename}"
            else:
                return False, f"No data file found: {self.filename}"
        except Exception as e:
            return False, f"Error deleting data: {str(e)}"