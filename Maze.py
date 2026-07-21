import tkinter as tk
from tkinter import ttk, messagebox
import heapq
import math
import random
import time
from collections import deque

class MazeSolverGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("A* Maze Solver")
        self.root.geometry("950x680")
        self.root.minsize(850, 600)
        self.root.configure(bg='#F0F4F8')
        
        # Maze parameters
        self.rows = 15
        self.cols = 18
        self.cell_size = 30
        self.grid = []
        self.start = None
        self.goal = None
        self.path = []
        self.visited = []
        self.is_solving = False
        self.speed = 50
        
        # Modern color scheme
        self.COLORS = {
            'empty': '#FFFFFF',
            'wall': '#2C3E50',
            'start': '#27AE60',
            'goal': '#E74C3C',
            'path': '#F39C12',
            'visited': '#5DADE2',
            'frontier': '#85C1E9',
            'grid_line': '#D5D8DC',
            'bg': '#F0F4F8'
        }
        
        self.setup_ui()
        self.create_random_maze()
        self.draw_maze()
        
    def setup_ui(self):
        # Main container
        main_frame = tk.Frame(self.root, bg='#FFFFFF', padx=15, pady=15)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title section
        title_frame = tk.Frame(main_frame, bg='#FFFFFF')
        title_frame.pack(fill=tk.X, pady=(0, 10))
        
        title_label = tk.Label(title_frame, text="🧭 A* Maze Solver", 
                              font=('Segoe UI', 16, 'bold'), 
                              fg='#2C3E50', bg='#FFFFFF')
        title_label.pack(side=tk.LEFT)
        
        subtitle = tk.Label(title_frame, text="Interactive Pathfinding Visualization", 
                           font=('Segoe UI', 9), fg='#7F8C8D', bg='#FFFFFF')
        subtitle.pack(side=tk.LEFT, padx=(10, 0))
        
        # Content frame with proper spacing
        content_frame = tk.Frame(main_frame, bg='#FFFFFF')
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Left: Canvas frame with proper padding
        canvas_container = tk.Frame(content_frame, bg='#FFFFFF')
        canvas_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 15))
        
        # Canvas with border - fills the container
        canvas_wrapper = tk.Frame(canvas_container, bg='#FFFFFF', highlightthickness=2,
                                 highlightbackground='#D5D8DC')
        canvas_wrapper.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)
        
        self.canvas = tk.Canvas(canvas_wrapper, bg='white', highlightthickness=0)
        self.canvas.pack(padx=2, pady=2, fill=tk.BOTH, expand=True)
        self.canvas.bind("<Button-1>", self.canvas_click)
        
        # Right: Controls - fixed width
        controls_frame = tk.Frame(content_frame, bg='#FFFFFF', width=190)
        controls_frame.pack(side=tk.RIGHT, fill=tk.Y)
        controls_frame.pack_propagate(False)
        
        # Control buttons
        btn_style = {
            'font': ('Segoe UI', 8),
            'width': 16,
            'pady': 3,
            'relief': tk.FLAT,
            'cursor': 'hand2'
        }
        
        # Button row for Generate and Clear
        btn_row = tk.Frame(controls_frame, bg='#FFFFFF')
        btn_row.pack(fill=tk.X, pady=2)
        
        gen_btn = tk.Button(btn_row, text="🎲 Generate", 
                           command=self.create_random_maze, 
                           bg='#5B6C7D', fg='white', **btn_style)
        gen_btn.pack(side=tk.LEFT, padx=(0, 2), expand=True, fill=tk.X)
        
        clear_btn = tk.Button(btn_row, text="🗑️ Clear", 
                             command=self.clear_maze, 
                             bg='#E74C3C', fg='white', **btn_style)
        clear_btn.pack(side=tk.LEFT, expand=True, fill=tk.X)
        
        # Clear Path button
        path_btn = tk.Button(controls_frame, text="🧹 Clear Path", 
                            command=self.clear_path, 
                            bg='#F39C12', fg='white', **btn_style)
        path_btn.pack(fill=tk.X, pady=2)
        
        # Separator
        ttk.Separator(controls_frame, orient='horizontal').pack(fill=tk.X, pady=5)
        
        # Heuristic
        heuristic_frame = tk.Frame(controls_frame, bg='#FFFFFF')
        heuristic_frame.pack(fill=tk.X, pady=3)
        
        tk.Label(heuristic_frame, text="Heuristic:", font=('Segoe UI', 8, 'bold'),
                fg='#2C3E50', bg='#FFFFFF').pack(anchor='w')
        
        self.heuristic_var = tk.StringVar(value="Manhattan")
        heuristic_menu = ttk.Combobox(heuristic_frame, textvariable=self.heuristic_var,
                                     values=["Manhattan", "Euclidean"], 
                                     state="readonly", font=('Segoe UI', 8))
        heuristic_menu.pack(fill=tk.X, pady=(2, 0))
        
        # Solve button
        solve_btn = tk.Button(controls_frame, text="🚀 Solve", 
                             command=self.solve_maze, 
                             bg='#27AE60', fg='white',
                             font=('Segoe UI', 9, 'bold'), 
                             width=16, height=1, relief=tk.FLAT, cursor='hand2')
        solve_btn.pack(pady=5)
        
        # Speed control
        speed_frame = tk.Frame(controls_frame, bg='#FFFFFF')
        speed_frame.pack(fill=tk.X, pady=2)
        
        speed_label_frame = tk.Frame(speed_frame, bg='#FFFFFF')
        speed_label_frame.pack(fill=tk.X)
        tk.Label(speed_label_frame, text="Speed:", font=('Segoe UI', 8, 'bold'),
                fg='#2C3E50', bg='#FFFFFF').pack(side=tk.LEFT)
        self.speed_label = tk.Label(speed_label_frame, text="50ms", 
                                   font=('Segoe UI', 8), fg='#27AE60', bg='#FFFFFF')
        self.speed_label.pack(side=tk.RIGHT)
        
        self.speed_var = tk.IntVar(value=50)
        speed_scale = tk.Scale(speed_frame, from_=10, to=200, orient=tk.HORIZONTAL,
                              variable=self.speed_var, bg='#FFFFFF', 
                              troughcolor='#D5D8DC', highlightthickness=0,
                              length=120, showvalue=0)
        speed_scale.pack(fill=tk.X, pady=1)
        speed_scale.config(command=lambda v: self.speed_label.config(text=f"{v}ms"))
        
        # Separator
        ttk.Separator(controls_frame, orient='horizontal').pack(fill=tk.X, pady=5)
        
        # Legend - compact 2 columns
        legend_frame = tk.Frame(controls_frame, bg='#F8F9FA', highlightthickness=1,
                               highlightbackground='#D5D8DC')
        legend_frame.pack(fill=tk.X, pady=3)
        
        tk.Label(legend_frame, text="Legend", font=('Segoe UI', 8, 'bold'),
                fg='#2C3E50', bg='#F8F9FA').pack(pady=(2, 1))
        
        legend_container = tk.Frame(legend_frame, bg='#F8F9FA')
        legend_container.pack(padx=5, pady=2)
        
        legend_items = [
            ('Start', '#27AE60'),
            ('Goal', '#E74C3C'),
            ('Wall', '#2C3E50'),
            ('Path', '#F39C12'),
            ('Visited', '#5DADE2'),
            ('Empty', '#FFFFFF')
        ]
        
        left_items = legend_items[:3]
        right_items = legend_items[3:]
        
        left_col = tk.Frame(legend_container, bg='#F8F9FA')
        left_col.pack(side=tk.LEFT, padx=(0, 8))
        
        right_col = tk.Frame(legend_container, bg='#F8F9FA')
        right_col.pack(side=tk.LEFT)
        
        for text, color in left_items:
            item_frame = tk.Frame(left_col, bg='#F8F9FA')
            item_frame.pack(anchor='w', pady=1)
            color_box = tk.Canvas(item_frame, width=11, height=11, 
                                bg=color, highlightthickness=1, 
                                highlightbackground='#BDC3C7')
            color_box.pack(side=tk.LEFT, padx=(0, 4))
            tk.Label(item_frame, text=text, font=('Segoe UI', 7),
                    fg='#2C3E50', bg='#F8F9FA').pack(side=tk.LEFT)
        
        for text, color in right_items:
            item_frame = tk.Frame(right_col, bg='#F8F9FA')
            item_frame.pack(anchor='w', pady=1)
            color_box = tk.Canvas(item_frame, width=11, height=11, 
                                bg=color, highlightthickness=1, 
                                highlightbackground='#BDC3C7')
            color_box.pack(side=tk.LEFT, padx=(0, 4))
            tk.Label(item_frame, text=text, font=('Segoe UI', 7),
                    fg='#2C3E50', bg='#F8F9FA').pack(side=tk.LEFT)
        
        # Statistics - compact horizontal
        stats_frame = tk.Frame(main_frame, bg='#F8F9FA', highlightthickness=1,
                             highlightbackground='#D5D8DC')
        stats_frame.pack(fill=tk.X, pady=(8, 0))
        
        stats_inner = tk.Frame(stats_frame, bg='#F8F9FA')
        stats_inner.pack(padx=10, pady=5)
        
        stats = [
            ('📏 Path', 'path_length_label'),
            ('🔍 Nodes', 'nodes_expanded_label'),
            ('⏱️ Time', 'search_time_label')
        ]
        
        for i, (icon, attr) in enumerate(stats):
            frame = tk.Frame(stats_inner, bg='#F8F9FA')
            frame.pack(side=tk.LEFT, padx=(0, 20) if i < 2 else 0)
            
            tk.Label(frame, text=icon, font=('Segoe UI', 9),
                    bg='#F8F9FA').pack(side=tk.LEFT)
            
            tk.Label(frame, text=":", font=('Segoe UI', 9),
                    bg='#F8F9FA').pack(side=tk.LEFT, padx=3)
            
            label = tk.Label(frame, text="-", font=('Segoe UI', 9, 'bold'),
                           fg='#2C3E50', bg='#F8F9FA')
            label.pack(side=tk.LEFT)
            setattr(self, attr, label)
        
        # Status bar
        status_frame = tk.Frame(main_frame, bg='#E8EDF3', highlightthickness=1,
                              highlightbackground='#D5D8DC')
        status_frame.pack(fill=tk.X, pady=(6, 0))
        
        self.status_label = tk.Label(status_frame, 
            text="👆 Click cell: Set Start (green) → Goal (red) → Add walls or Solve!",
            font=('Segoe UI', 8), fg='#5B6C7D', bg='#E8EDF3', anchor='w')
        self.status_label.pack(padx=8, pady=4)
        
        # Bind resize event
        self.canvas.bind('<Configure>', self.on_canvas_resize)
    
    def on_canvas_resize(self, event):
        self.update_canvas_size()
    
    def update_canvas_size(self):
        try:
            canvas_width = self.canvas.winfo_width()
            canvas_height = self.canvas.winfo_height()
            
            if canvas_width > 50 and canvas_height > 50:
                # Calculate cell size to fill the canvas perfectly
                cell_size_w = canvas_width // self.cols
                cell_size_h = canvas_height // self.rows
                self.cell_size = min(cell_size_w, cell_size_h)
                self.cell_size = max(self.cell_size, 18)  # Minimum
                self.cell_size = min(self.cell_size, 40)  # Maximum
                
                self.draw_maze()
        except:
            pass
    
    def create_random_maze(self):
        if self.is_solving:
            return
            
        self.grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.start = None
        self.goal = None
        self.path = []
        self.visited = []
        
        self.generate_reachable_maze()
        
        self.start = (0, 0)
        self.goal = (self.rows - 1, self.cols - 1)
        self.grid[0][0] = 0
        self.grid[self.rows-1][self.cols-1] = 0
        
        self.update_stats()
        self.draw_maze()
        self.status_label.config(text="✨ New maze generated! Click to set Start and Goal.")
    
    def generate_reachable_maze(self):
        path_cells = set()
        current = (0, 0)
        path_cells.add(current)
        
        while current != (self.rows - 1, self.cols - 1):
            row, col = current
            possible_moves = []
            
            if row < self.rows - 1:
                possible_moves.append((row + 1, col))
            if col < self.cols - 1:
                possible_moves.append((row, col + 1))
            if row > 0:
                possible_moves.append((row - 1, col))
            if col > 0:
                possible_moves.append((row, col - 1))
            
            goal_r, goal_c = self.rows - 1, self.cols - 1
            possible_moves.sort(key=lambda x: abs(x[0] - goal_r) + abs(x[1] - goal_c))
            next_move = random.choice(possible_moves[:3])
            path_cells.add(next_move)
            current = next_move
        
        for i in range(self.rows):
            for j in range(self.cols):
                if (i, j) not in path_cells and random.random() < 0.35:
                    self.grid[i][j] = 1
                else:
                    self.grid[i][j] = 0
        
        self.grid[0][0] = 0
        self.grid[self.rows-1][self.cols-1] = 0
    
    def clear_maze(self):
        if self.is_solving:
            return
        self.grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.start = None
        self.goal = None
        self.path = []
        self.visited = []
        self.update_stats()
        self.draw_maze()
        self.status_label.config(text="🗑️ Maze cleared! Set Start and Goal.")
    
    def clear_path(self):
        if self.is_solving:
            return
        self.path = []
        self.visited = []
        self.update_stats()
        self.draw_maze()
        self.status_label.config(text="🧹 Path cleared!")
    
    def canvas_click(self, event):
        if self.is_solving:
            return
            
        x = event.x
        y = event.y
        
        col = x // self.cell_size
        row = y // self.cell_size
        
        if not (0 <= row < self.rows and 0 <= col < self.cols):
            return
        
        if (row, col) == self.start:
            self.start = None
            self.status_label.config(text="Start removed. Click to set new Start.")
        elif (row, col) == self.goal:
            self.goal = None
            self.status_label.config(text="Goal removed. Click to set new Goal.")
        elif self.grid[row][col] == 0:
            if self.start is None:
                self.start = (row, col)
                self.status_label.config(text=f"✅ Start at ({row}, {col}). Set Goal.")
            elif self.goal is None and (row, col) != self.start:
                self.goal = (row, col)
                self.status_label.config(text=f"🎯 Goal at ({row}, {col}). Ready to solve!")
            else:
                self.grid[row][col] = 1 if self.grid[row][col] == 0 else 0
                self.status_label.config(text=f"🧱 Wall toggled at ({row}, {col})")
        else:
            self.grid[row][col] = 0
            self.status_label.config(text=f"Wall removed at ({row}, {col})")
        
        self.path = []
        self.visited = []
        self.update_stats()
        self.draw_maze()
    
    def draw_maze(self):
        self.canvas.delete("all")
        
        # Draw grid
        for i in range(self.rows):
            for j in range(self.cols):
                x1 = j * self.cell_size
                y1 = i * self.cell_size
                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size
                
                if (i, j) == self.start:
                    color = self.COLORS['start']
                elif (i, j) == self.goal:
                    color = self.COLORS['goal']
                elif (i, j) in self.path:
                    color = self.COLORS['path']
                elif (i, j) in self.visited:
                    color = self.COLORS['visited']
                elif self.grid[i][j] == 1:
                    color = self.COLORS['wall']
                else:
                    color = self.COLORS['empty']
                
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline=self.COLORS['grid_line'])
    
    def manhattan_distance(self, a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])
    
    def euclidean_distance(self, a, b):
        return math.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)
    
    def get_neighbors(self, pos):
        row, col = pos
        neighbors = []
        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nr, nc = row + dr, col + dc
            if 0 <= nr < self.rows and 0 <= nc < self.cols and self.grid[nr][nc] == 0:
                neighbors.append((nr, nc))
        return neighbors
    
    def solve_maze(self):
        if self.is_solving:
            return
            
        if not self.start or not self.goal:
            messagebox.showwarning("Missing Points", "⚠️ Please set both Start and Goal!")
            return
        
        if self.start == self.goal:
            messagebox.showinfo("Same Point", "Start and Goal are the same!")
            return
        
        if not self.is_reachable():
            messagebox.showwarning("Unreachable", "❌ Goal is not reachable!\nGenerate a new maze.")
            return
        
        self.is_solving = True
        self.path = []
        self.visited = []
        self.status_label.config(text="🔍 Searching for optimal path...")
        self.root.update()
        
        result = self.a_star_search_with_visualization()
        
        self.is_solving = False
        if result:
            self.status_label.config(text="✅ Path found! Check statistics.")
        else:
            self.status_label.config(text="❌ No path found!")
        self.draw_maze()
    
    def is_reachable(self):
        if not self.start or not self.goal:
            return False
        
        if self.start == self.goal:
            return True
        
        visited = set([self.start])
        queue = deque([self.start])
        
        while queue:
            current = queue.popleft()
            if current == self.goal:
                return True
            for neighbor in self.get_neighbors(current):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return False
    
    def a_star_search_with_visualization(self):
        start_time = time.time()
        
        heap = []
        counter = 0
        heapq.heappush(heap, (0, counter, self.start))
        
        g_score = {self.start: 0}
        f_score = {self.start: self.heuristic(self.start, self.goal)}
        came_from = {}
        visited_set = set()
        nodes_expanded = 0
        self.visited = []
        
        while heap:
            current_f, _, current = heapq.heappop(heap)
            
            if current in visited_set:
                continue
            
            visited_set.add(current)
            nodes_expanded += 1
            
            if current != self.start and current != self.goal:
                self.visited = list(visited_set)
                self.draw_maze()
                self.root.update()
                time.sleep(self.speed_var.get() / 1000.0)
            
            if current == self.goal:
                path = []
                while current in came_from:
                    path.append(current)
                    current = came_from[current]
                path.append(self.start)
                path.reverse()
                
                elapsed_time = time.time() - start_time
                self.path = path
                self.update_stats(path_length=len(path)-1, 
                                nodes_expanded=nodes_expanded, 
                                search_time=elapsed_time)
                self.draw_maze()
                messagebox.showinfo("Success!", 
                                   f"✅ Path found!\n\n📏 Length: {len(path)-1}\n"
                                   f"🔍 Nodes: {nodes_expanded}\n"
                                   f"⏱️ Time: {elapsed_time:.4f}s")
                return path
            
            for neighbor in self.get_neighbors(current):
                if neighbor in visited_set:
                    continue
                
                tentative_g = g_score[current] + 1
                
                if neighbor not in g_score or tentative_g < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f = tentative_g + self.heuristic(neighbor, self.goal)
                    f_score[neighbor] = f
                    counter += 1
                    heapq.heappush(heap, (f, counter, neighbor))
        
        elapsed_time = time.time() - start_time
        self.update_stats(nodes_expanded=nodes_expanded, search_time=elapsed_time)
        return None
    
    def heuristic(self, a, b):
        if self.heuristic_var.get() == "Manhattan":
            return self.manhattan_distance(a, b)
        else:
            return self.euclidean_distance(a, b)
    
    def update_stats(self, path_length=None, nodes_expanded=None, search_time=None):
        if path_length is not None:
            self.path_length_label.config(text=str(path_length))
        if nodes_expanded is not None:
            self.nodes_expanded_label.config(text=str(nodes_expanded))
        if search_time is not None:
            self.search_time_label.config(text=f"{search_time:.3f}s")

def main():
    root = tk.Tk()
    app = MazeSolverGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()