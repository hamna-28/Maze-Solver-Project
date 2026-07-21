# 🧭 A* Maze Solver

An interactive GUI-based maze solving application that visualizes the A* pathfinding algorithm in real-time. Built with Python and Tkinter.

## 🎯 Overview

The A* Maze Solver is an educational tool designed to demonstrate how the A* pathfinding algorithm works in practice. It provides a visual, interactive environment where users can:
- Create and customize mazes
- Watch the algorithm explore paths in real-time
- Understand how different heuristics affect pathfinding
- Visualize the search process step by step

## ✨ Features

### Core Functionality
- **Interactive Maze Generation**: Click to create custom mazes or generate random ones
- **Real-time Visualization**: Watch the algorithm explore nodes and find the shortest path
- **Multiple Heuristics**: Switch between Manhattan and Euclidean distance heuristics
- **Speed Control**: Adjust visualization speed (10ms - 200ms)
- **Comprehensive Statistics**: Track path length, nodes expanded, and search time

### User Interface
- **Clean Modern Design**: Professional, intuitive interface
- **Color-Coded Legend**: Easy identification of different cell types
- **Responsive Layout**: Adapts to different window sizes
- **Status Bar**: Real-time feedback and instructions
- **Interactive Controls**: All features accessible via buttons

### Maze Features
- **Guaranteed Reachable Paths**: Generated mazes always have a solution
- **Custom Wall Placement**: Click to add or remove walls
- **Start/Goal Selection**: Click to set start and goal positions
- **Clear Options**: Reset maze, clear path, or start fresh

## 📸 Screenshots

### Main Interface
```
+------------------------------------------------------------------+
|  🧭 A* Maze Solver           Interactive Pathfinding Visualization |
+------------------------------------------------------------------+
|                                                                   |
|  [Grid/Maze Visualization]     |  🎲 Generate                     |
|                                 |  🗑️ Clear                       |
|                                 |  🧹 Clear Path                 |
|                                 |                                 |
|                                 |  Heuristic:                     |
|                                 |  [Manhattan ▼]                 |
|                                 |                                 |
|                                 |  🚀 Solve                       |
|                                 |                                 |
|                                 |  Speed:  50ms                   |
|                                 |  [==========o=========]         |
|                                 |                                 |
|                                 |  Legend                         |
|                                 |  ■ Start   ■ Wall              |
|                                 |  ■ Goal    ■ Path              |
|                                 |  ■ Visited ■ Empty             |
|                                                                   |
+------------------------------------------------------------------+
|  📏 Path: 24   🔍 Nodes: 55   ⏱️ Time: 0.003s                    |
+------------------------------------------------------------------+
|  👆 Click cell: Set Start (green) → Goal (red) → Add walls/Solve |
+------------------------------------------------------------------+
```

### Visualization Colors
- **🟢 Green**: Start point
- **🔴 Red**: Goal point
- **⚫ Dark**: Walls (blocked cells)
- **🟡 Yellow**: Shortest path found
- **🔵 Light Blue**: Visited/explored nodes
- **⬜ White**: Empty traversable cells

## 🚀 Installation

### Prerequisites
- Python 3.6 or higher
- Tkinter (usually comes pre-installed with Python)

### Step-by-Step Installation

1. **Clone the Repository**
```bash
git clone https://github.com/yourusername/astar-maze-solver.git
cd astar-maze-solver
```

2. **Create a Virtual Environment (Optional but Recommended)**
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

### Requirements.txt
```txt
# No external dependencies required
# Only standard Python libraries are used:
# - tkinter (GUI)
# - heapq (Priority Queue)
# - math (Heuristics)
# - random (Maze Generation)
# - time (Performance Tracking)
# - collections (BFS for reachability)
```

4. **Run the Application**
```bash
python maze_solver.py
```

## 🎮 How to Use

### Quick Start Guide

1. **Generate a Maze**
   - Click "🎲 Generate" to create a random maze
   - The maze will always have a valid path from start to goal

2. **Set Start and Goal**
   - **Start**: Click any empty (white) cell
   - **Goal**: Click another empty cell
   - The start cell turns green and goal turns red

3. **Add/Remove Walls**
   - Click any empty cell to add a wall (turns dark)
   - Click any wall to remove it (turns white)

4. **Solve the Maze**
   - Click "🚀 Solve" to run the A* algorithm
   - Watch the algorithm explore cells in real-time
   - The shortest path will appear in yellow

5. **Adjust Speed**
   - Use the slider to control visualization speed
   - Faster speeds for quick results, slower for detailed observation

6. **Switch Heuristics**
   - Choose between Manhattan and Euclidean
   - Compare how different heuristics affect the search

### Interactive Controls

| Button | Function |
|--------|----------|
| 🎲 Generate | Creates a new random maze with guaranteed path |
| 🗑️ Clear | Removes everything (maze, start, goal) |
| 🧹 Clear Path | Clears only the path and visited nodes |
| 🚀 Solve | Runs A* search with current settings |
| Speed Slider | Adjusts animation speed (10-200ms) |

## 🧮 Algorithm Details

### A* Search Algorithm

The A* algorithm combines the benefits of Dijkstra's algorithm (guaranteed shortest path) with heuristic-guided search for efficiency.

**Key Components:**

1. **Cost Function (g-score)**
   - Cost from start to current node
   - Each move costs 1 (4-directional movement)

2. **Heuristic Function (h-score)**
   - Estimate of cost from current to goal
   - **Manhattan**: `|x1-x2| + |y1-y2|` (for grid movement)
   - **Euclidean**: `√((x1-x2)² + (y1-y2)²)` (straight-line distance)

3. **Evaluation Function (f-score)**
   - `f(n) = g(n) + h(n)`
   - Nodes with lower f-score are explored first

### Algorithm Steps

```
1. Initialize open set with start node
2. While open set is not empty:
   a. Pick node with lowest f-score from open set
   b. If node is goal, reconstruct and return path
   c. Move node to closed set
   d. For each neighbor:
      - Calculate tentative g-score
      - If better, update parent and scores
      - Add to open set
3. If open set becomes empty, no path exists
```

### Complexity Analysis

- **Time Complexity**: O(b^d) where b is branching factor (4) and d is solution depth
- **Space Complexity**: O(b^d) for storing nodes in memory
- **Optimal**: Yes (with admissible heuristic)
- **Complete**: Yes (will find solution if one exists)

## 🔧 Technical Specifications

### Requirements
- **Python**: 3.6+
- **GUI Framework**: Tkinter (built-in)
- **Memory**: ~50MB RAM
- **Disk Space**: < 1MB

### Features Implemented
- ✅ Interactive GUI with Tkinter
- ✅ Random maze generation with guaranteed path
- ✅ A* algorithm with two heuristics
- ✅ Real-time visualization
- ✅ Speed control
- ✅ Comprehensive statistics
- ✅ Responsive design
- ✅ Color-coded legend

### Testing
```bash
# No external testing framework needed
# Manual testing recommended:
1. Generate random mazes of various sizes
2. Test both heuristics
3. Verify unreachable scenarios
4. Test wall toggling
5. Check statistics accuracy
```

## 📁 Project Structure

```
astar-maze-solver/
│
├── maze_solver.py          # Main application file
├── README.md               # This file
├── requirements.txt        # Dependencies (empty)
│
└── assets/                 # (Optional) Screenshots
    └── screenshot.png
```

### Code Organization

```python
class MazeSolverGUI:
    # UI Setup
    - setup_ui()
    - on_resize()
    - update_canvas_size()
    
    # Maze Operations
    - create_random_maze()
    - generate_reachable_maze()
    - clear_maze()
    - clear_path()
    
    # Visualization
    - draw_maze()
    - canvas_click()
    
    # A* Algorithm
    - solve_maze()
    - a_star_search_with_visualization()
    - is_reachable()
    - get_neighbors()
    
    # Heuristics
    - manhattan_distance()
    - euclidean_distance()
    - heuristic()
    
    # Statistics
    - update_stats()
```

## 🎯 Use Cases

### Educational
- Learn how A* algorithm works
- Understand heuristic impact
- Visualize pathfinding concepts
- Compare different heuristics

### Research
- Test pathfinding algorithms
- Experiment with maze generation
- Analyze algorithm performance

### Fun
- Create and solve custom mazes
- Challenge friends to solve mazes
- Explore different maze configurations

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

### Ways to Contribute
1. **Report Bugs**: Submit issues for any bugs found
2. **Feature Requests**: Suggest new features or improvements
3. **Code Contributions**: Submit pull requests with enhancements
4. **Documentation**: Improve README or add comments
5. **Testing**: Test on different systems and report issues

### Development Setup
```bash
# Fork the repository
# Clone your fork
git clone https://github.com/yourusername/astar-maze-solver.git
cd astar-maze-solver

# Create a feature branch
git checkout -b feature/amazing-feature

# Make your changes
# Test thoroughly

# Commit and push
git add .
git commit -m "Add amazing feature"
git push origin feature/amazing-feature

# Create a Pull Request
```

### Coding Standards
- Follow PEP 8 style guide
- Add comments for complex logic
- Update README for new features
- Test before submitting

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

```
MIT License

Copyright (c) 2024 A* Maze Solver

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

## 🙏 Acknowledgments

- **A* Algorithm**: Originally described by Peter Hart, Nils Nilsson, and Bertram Raphael
- **Tkinter**: Python's standard GUI toolkit
- **Open Source Community**: For inspiration and resources

## 📞 Support

For support, email: your.email@example.com

## 🔮 Future Improvements

- [ ] Add diagonal movement option
- [ ] Implement multiple pathfinding algorithms (Dijkstra, BFS, DFS)
- [ ] Save/Load maze configurations
- [ ] Export paths as images
- [ ] Keyboard shortcuts
- [ ] Larger maze support
- [ ] Interactive tutorial mode
- [ ] Performance optimization
- [ ] Dark/Light theme toggle

---

**Made with ❤️ for learning and fun!**
