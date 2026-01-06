# Intelligent Code Repository Manager
A Python-based code snippet manager that helps you store, search, and manage code snippets efficiently using core Data Structures & Algorithms.

# What This Project Does
- Store and manage code snippets
- Search snippets quickly
- Autocomplete snippet names
- Track snippet usage
- Maintain version history (undo / redo)
- Prevent deleting snippets with dependencies
- Save and load data using JSON

# Features
- **Fast Search**: O(log n) snippet retrieval using AVL Tree  
- **Smart Autocomplete**: Prefix-based search using Trie  
- **Version Control**: Undo / Redo support  
- **Popularity Tracking**: Snippet usage ranking  
- **Dependency Management**: Graph-based safety checks  
- **Persistent Storage**: JSON serialization  
- **Recent History**: Quick access to recent snippets  

## Data Structures Used
AVL Tree – Fast snippet search
Trie – Autocomplete
BST – Popularity ranking
Linked List – Version history
Stack – Undo / Redo
Queue – Recent snippets
Graph – Dependency tracking

This project focuses on applying DSA concepts in a real-world scenario.

## Installation
### Prerequisites
- Python 3.7 or higher
- Git

### Setup
1. Clone the repository:
```bash
git clone https://github.com/Manavsoni2005/code-repository-manager.git
cd code-repository-manager
```
2. Run the application:
```bash
python main.py
```

## Usage
### Adding a Snippet
Choose option 1
Enter snippet name, code, and tags (comma-separated)

### Searching for a Snippet
Choose option 2
Enter snippet ID to view details and increment usage count

### Autocomplete
Choose option 3
Enter prefix to see matching snippets by name or tag

### Version Control
Option 4: Update snippet (creates new version)
Option 5: Undo last operation
Option 6: Redo undone operation

### Dependency Management
Option 9: Add dependency between snippets
Option 10: Check if snippet is safe to delete
Option 11: Delete snippet (only if no dependencies)

## Project Structure
```text
code-repository-manager/
│
├── DataStructures/          # Core data structure implementations
│   ├── avl_treee.py         # AVL Tree for fast snippet search
│   ├── bst.py               # Binary Search Tree for popularity tracking
│   ├── graph.py             # Dependency graph management
│   ├── linked_list.py       # Version history handling
│   ├── queue.py             # Recently accessed snippets queue
│   ├── stack.py             # Undo / Redo operations
│   └── trie.py              # Autocomplete using Trie
│
├── models/
│   └── snippet.py           # Snippet data model
│
├── main.py                  # Command-line interface (entry point)
├── manager.py               # Core business logic
├── storage.py               # JSON persistence layer
└── README.md                # Project documentation
```

## Key Concepts Demonstrated
- Self-Balancing Trees: AVL tree maintains O(log n) operations
- Prefix Trees: Trie enables efficient autocomplete
- Graph Algorithms: Dependency resolution and cycle detection
- Design Patterns: Separation of concerns, modular architecture
- Data Persistence: JSON serialization and deserialization
- Version Control: Bidirectional linked list for history navigation

## Future Enhancements
- Add unit tests with pytest
- Create GUI using tkinter or Flask
- Implement code syntax highlighting
- Add export functionality (Markdown, PDF)
- Support for snippet categories/folders
- Search by multiple criteria
- Cloud sync capability

## Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

## License
This project is open source and available under the MIT License.

## Author
**MANAV SONI**
- GitHub: [@Manavsoni2005](https://github.com/Manavsoni2005)
- LinkedIn: [Manav Soni](https://linkedin.com/in/manav-soni-a72a07342)

## Acknowledgments
Built as a demonstration of data structures and algorithms for educational purposes.
Star this repository if you found it helpful!
