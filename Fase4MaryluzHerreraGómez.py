import tkinter as tk
from tkinter import messagebox

# ==============================================================================
# VARIABLES Y ESTILOS VISUALES DE LA INTERFAZ
# ==============================================================================
STYLE_MAIN_BG = "#2D1B2D"
STYLE_PANEL_BG = "#3D233A"
STYLE_CARD_BG = "#4A2847"
STYLE_ACCENT_BG = "#5A3056"
STYLE_PRIMARY_BTN = "#D86B9D"
STYLE_SECONDARY_BTN = "#B85286"
STYLE_DANGER_BTN = "#E85D75"
STYLE_WARNING_BTN = "#F2A65A"
STYLE_TXT_MAIN = "#FFF0F5"
STYLE_TXT_MUTED = "#E6C2D4"
STYLE_BORDER = "#804070"
STYLE_CANVAS_BG = "#1F121F"

STYLE_NODE_REGULAR = "#C77DFF"
STYLE_NODE_ROOT = "#FF99C8"
STYLE_NODE_SEARCH = "#FFD166"
STYLE_NODE_TRAVERSAL = "#F4ACB7"
STYLE_NODE_TEXT = "#2B1A29"
STYLE_LINE = "#E8A5C8"


# ==============================================================================
# CLASE NODO DEL ÁRBOL BINARIO DE BÚSQUEDA
# ==============================================================================
class TreeNode:
    def __init__(self, value):
        self.val = value
        self.left = None   # Puntero al hijo izquierdo (valores menores)
        self.right = None  # Puntero al hijo derecho (valores mayores)
        self.x = 0         # Coordenada X en el lienzo
        self.y = 0         # Coordenada Y en el lienzo


# ==============================================================================
# CLASE ÁRBOL BINARIO DE BÚSQUEDA (BST) - LÓGICA DE ESTRUCTURA DE DATOS
# ==============================================================================
class BinarySearchTree:
    def __init__(self):
        self.root = None  # Nodo raiz inicial del arbol

    def insert(self, value):
        if self.root is None:
            self.root = TreeNode(value)
            return True, "Node inserted successfully as root."

        if self._contains(self.root, value):
            return False, f"Node {value} already exists in the tree."

        if self._will_exceed_max_depth(self.root, value, current_depth=1):
            return False, (
                f"Cannot insert node {value}.\n"
                f"This tree is limited to 4 levels.\n"
                f"Adding this node would create a level 5.\n"
                f"Clear the tree or choose a different value."
            )

        self._insert_recursive(self.root, value)
        return True, "Node inserted successfully."

    def _will_exceed_max_depth(self, current, value, current_depth):
        if current_depth >= 4:
            if value < current.val and current.left is None:
                return True
            if value > current.val and current.right is None:
                return True

        if value < current.val:
            if current.left is not None:
                return self._will_exceed_max_depth(current.left, value, current_depth + 1)
        elif value > current.val:
            if current.right is not None:
                return self._will_exceed_max_depth(current.right, value, current_depth + 1)

        return False

    def _contains(self, current, value):
        if current is None:
            return False
        if value == current.val:
            return True
        elif value < current.val:
            return self._contains(current.left, value)
        else:
            return self._contains(current.right, value)

    def _insert_recursive(self, current, value):
        if value < current.val:
            if current.left is None:
                current.left = TreeNode(value)
            else:
                self._insert_recursive(current.left, value)
        elif value > current.val:
            if current.right is None:
                current.right = TreeNode(value)
            else:
                self._insert_recursive(current.right, value)

    def get_height(self, node):
        if node is None:
            return 0
        return 1 + max(self.get_height(node.left), self.get_height(node.right))

    def count_nodes(self, node):
        if node is None:
            return 0
        return 1 + self.count_nodes(node.left) + self.count_nodes(node.right)

    def count_leaves(self, node):
        if node is None:
            return 0
        if node.left is None and node.right is None:
            return 1
        return self.count_leaves(node.left) + self.count_leaves(node.right)

    def search(self, value):
        path = []
        current = self.root
        found = False
        while current is not None:
            path.append(current.val)
            if value == current.val:
                found = True
                break
            elif value < current.val:
                current = current.left
            else:
                current = current.right
        return path, found

    def preorder(self, node, result=None):
        if result is None:
            result = []
        if node is not None:
            result.append(node.val)
            self.preorder(node.left, result)
            self.preorder(node.right, result)
        return result

    def inorder(self, node, result=None):
        if result is None:
            result = []
        if node is not None:
            self.inorder(node.left, result)
            result.append(node.val)
            self.inorder(node.right, result)
        return result

    def postorder(self, node, result=None):
        if result is None:
            result = []
        if node is not None:
            self.postorder(node.left, result)
            self.postorder(node.right, result)
            result.append(node.val)
        return result


# ==============================================================================
# INTERFAZ GRÁFICA DE USUARIO (TKINTER) - ACCESO DIRECTO PARA FASE 5
# ==============================================================================
class BSTExplorerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Fase4MaryluzHerreraGomez — BST Explorer")
        self.root.geometry("1000x700")
        self.root.minsize(950, 650)
        self.root.configure(bg=STYLE_MAIN_BG)

        self.bst = BinarySearchTree()
        self.highlighted_path = []

        # Inicia directamente en la pantalla principal del arbol
        self.create_main_screen()

    def create_main_screen(self):
        header = tk.Frame(self.root, bg=STYLE_PANEL_BG, height=45, highlightbackground=STYLE_BORDER, highlightthickness=1)
        header.pack(fill=tk.X, side=tk.TOP)
        header.pack_propagate(False)

        tk.Label(
            header, text="🌸 BST Explorer — Binary Search Tree",
            font=("Segoe UI", 12, "bold"), fg=STYLE_TXT_MAIN, bg=STYLE_PANEL_BG
        ).pack(side=tk.LEFT, padx=15)

        tk.Label(
            header, text="Student: Maryluz Herrera Gómez | Course: Data Structures (301305)",
            font=("Segoe UI", 9), fg=STYLE_TXT_MUTED, bg=STYLE_PANEL_BG
        ).pack(side=tk.RIGHT, padx=15)

        main_container = tk.Frame(self.root, bg=STYLE_MAIN_BG)
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # --- PANEL IZQUIERDO: CONTROLES, ESTADÍSTICAS Y LEYENDA ---
        sidebar = tk.Frame(main_container, bg=STYLE_CARD_BG, width=240, highlightbackground=STYLE_BORDER, highlightthickness=1)
        sidebar.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar, text="⚙ Controls", font=("Segoe UI", 12, "bold"),
            fg=STYLE_TXT_MAIN, bg=STYLE_CARD_BG
        ).pack(anchor="w", padx=15, pady=(15, 5))

        tk.Label(
            sidebar, text="Node Value (Integer):", font=("Segoe UI", 9),
            fg=STYLE_TXT_MUTED, bg=STYLE_CARD_BG
        ).pack(anchor="w", padx=15)

        self.node_entry = tk.Entry(
            sidebar, font=("Consolas", 12), bg=STYLE_PANEL_BG,
            fg=STYLE_TXT_MAIN, insertbackground=STYLE_TXT_MAIN, bd=1, relief=tk.SOLID
        )
        self.node_entry.pack(fill=tk.X, padx=15, pady=5, ipady=3)
        self.node_entry.bind("<Return>", lambda e: self.add_node())

        btn_add = tk.Button(
            sidebar, text="✚ Add Node", font=("Segoe UI", 10, "bold"),
            bg=STYLE_PRIMARY_BTN, fg=STYLE_TXT_MAIN, bd=0, cursor="hand2", command=self.add_node
        )
        btn_add.pack(fill=tk.X, padx=15, pady=4, ipady=4)

        btn_search = tk.Button(
            sidebar, text="🔍 Search Node", font=("Segoe UI", 10, "bold"),
            bg=STYLE_SECONDARY_BTN, fg=STYLE_TXT_MAIN, bd=0, cursor="hand2", command=self.search_node
        )
        btn_search.pack(fill=tk.X, padx=15, pady=4, ipady=4)

        btn_clear = tk.Button(
            sidebar, text="🧹 Clear Tree", font=("Segoe UI", 10, "bold"),
            bg=STYLE_WARNING_BTN, fg=STYLE_TXT_MAIN, bd=0, cursor="hand2", command=self.clear_tree
        )
        btn_clear.pack(fill=tk.X, padx=15, pady=4, ipady=4)

        btn_exit = tk.Button(
            sidebar, text="🚪 Exit", font=("Segoe UI", 10, "bold"),
            bg=STYLE_DANGER_BTN, fg=STYLE_TXT_MAIN, bd=0, cursor="hand2", command=self.root.destroy
        )
        btn_exit.pack(fill=tk.X, padx=15, pady=4, ipady=4)

        tk.Frame(sidebar, bg=STYLE_BORDER, height=1).pack(fill=tk.X, padx=15, pady=15)

        tk.Label(
            sidebar, text="📊 Tree Statistics", font=("Segoe UI", 11, "bold"),
            fg=STYLE_TXT_MAIN, bg=STYLE_CARD_BG
        ).pack(anchor="w", padx=15)

        self.lbl_nodes = tk.Label(sidebar, text="Nodes: 0", font=("Consolas", 9), fg=STYLE_TXT_MUTED, bg=STYLE_CARD_BG)
        self.lbl_nodes.pack(anchor="w", padx=25, pady=2)

        self.lbl_height = tk.Label(sidebar, text="Height: 0", font=("Consolas", 9), fg=STYLE_TXT_MUTED, bg=STYLE_CARD_BG)
        self.lbl_height.pack(anchor="w", padx=25, pady=2)

        self.lbl_leaves = tk.Label(sidebar, text="Leaves: 0", font=("Consolas", 9), fg=STYLE_TXT_MUTED, bg=STYLE_CARD_BG)
        self.lbl_leaves.pack(anchor="w", padx=25, pady=2)

        tk.Frame(sidebar, bg=STYLE_BORDER, height=1).pack(fill=tk.X, padx=15, pady=15)

        tk.Label(
            sidebar, text="📌 Legend", font=("Segoe UI", 11, "bold"),
            fg=STYLE_TXT_MAIN, bg=STYLE_CARD_BG
        ).pack(anchor="w", padx=15, pady=(0, 5))

        legends = [
            ("Regular node", STYLE_NODE_REGULAR),
            ("Root node", STYLE_NODE_ROOT),
            ("Search path", STYLE_NODE_SEARCH),
            ("Traversal node", STYLE_NODE_TRAVERSAL)
        ]

        for text, color_ref in legends:
            item_frame = tk.Frame(sidebar, bg=STYLE_CARD_BG)
            item_frame.pack(fill=tk.X, padx=20, pady=2)
            c = tk.Canvas(item_frame, width=14, height=14, bg=STYLE_CARD_BG, highlightthickness=0)
            c.pack(side=tk.LEFT)
            c.create_oval(2, 2, 12, 12, fill=color_ref, outline="")
            tk.Label(item_frame, text=text, font=("Segoe UI", 8), fg=STYLE_TXT_MUTED, bg=STYLE_CARD_BG).pack(side=tk.LEFT, padx=5)

        # --- PANEL DERECHO: PANELES DE DIBUJO ---
        right_panel = tk.Frame(main_container, bg=STYLE_MAIN_BG)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        tree_frame = tk.Frame(right_panel, bg=STYLE_CARD_BG, highlightbackground=STYLE_BORDER, highlightthickness=1)
        tree_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        tk.Label(
            tree_frame, text="🌳 BST Tree (Max 4 Levels)", font=("Segoe UI", 10, "bold"),
            fg=STYLE_TXT_MAIN, bg=STYLE_CARD_BG
        ).pack(anchor="w", padx=10, pady=5)

        self.tree_canvas = tk.Canvas(tree_frame, bg=STYLE_CANVAS_BG, highlightthickness=0)
        self.tree_canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
        self.tree_canvas.bind("<Configure>", lambda e: self.update_visualization())

        traversals_frame = tk.Frame(right_panel, bg=STYLE_MAIN_BG, height=140)
        traversals_frame.pack(fill=tk.X, side=tk.BOTTOM)

        f_pre = tk.Frame(traversals_frame, bg=STYLE_CARD_BG, highlightbackground=STYLE_BORDER, highlightthickness=1)
        f_pre.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        tk.Label(f_pre, text="▶ Pre-order", font=("Segoe UI", 9, "bold"), fg=STYLE_TXT_MAIN, bg=STYLE_CARD_BG).pack(anchor="w", padx=5, pady=2)
        self.canvas_pre = tk.Canvas(f_pre, bg=STYLE_CANVAS_BG, height=90, highlightthickness=0)
        self.canvas_pre.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0, 5))

        f_in = tk.Frame(traversals_frame, bg=STYLE_CARD_BG, highlightbackground=STYLE_BORDER, highlightthickness=1)
        f_in.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        tk.Label(f_in, text="▶ In-order", font=("Segoe UI", 9, "bold"), fg=STYLE_TXT_MAIN, bg=STYLE_CARD_BG).pack(anchor="w", padx=5, pady=2)
        self.canvas_in = tk.Canvas(f_in, bg=STYLE_CANVAS_BG, height=90, highlightthickness=0)
        self.canvas_in.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0, 5))

        f_post = tk.Frame(traversals_frame, bg=STYLE_CARD_BG, highlightbackground=STYLE_BORDER, highlightthickness=1)
        f_post.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(5, 0))
        tk.Label(f_post, text="▶ Post-order", font=("Segoe UI", 9, "bold"), fg=STYLE_TXT_MAIN, bg=STYLE_CARD_BG).pack(anchor="w", padx=5, pady=2)
        self.canvas_post = tk.Canvas(f_post, bg=STYLE_CANVAS_BG, height=90, highlightthickness=0)
        self.canvas_post.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0, 5))

    def add_node(self):
        raw_val = self.node_entry.get().strip()
        if not raw_val:
            return

        try:
            val = int(raw_val)
        except ValueError:
            messagebox.showerror(
                "System Error",
                f"'{raw_val}' is not a valid integer.\nOnly whole numbers are accepted (e.g. 15, 8, 42)."
            )
            self.node_entry.delete(0, tk.END)
            return

        success, msg = self.bst.insert(val)
        if not success:
            error_title = "Duplicate Node" if "already exists" in msg else "Maximum Height Reached"
            messagebox.showerror(error_title, msg)
        else:
            self.highlighted_path = []
            self.update_visualization()

        self.node_entry.delete(0, tk.END)

    def search_node(self):
        raw_val = self.node_entry.get().strip()
        if not raw_val:
            return

        try:
            val = int(raw_val)
        except ValueError:
            messagebox.showerror(
                "System Error",
                f"'{raw_val}' is not a valid integer.\nOnly whole numbers are accepted (e.g. 15, 8, 42)."
            )
            self.node_entry.delete(0, tk.END)
            return

        path, found = self.bst.search(val)
        self.highlighted_path = path
        self.update_visualization()

        if found:
            messagebox.showinfo("Search Result", f"Node {val} was found in the tree!\nSearch path: {path}")
        else:
            messagebox.showwarning("Search Result", f"Node {val} was not found in the tree.\nSearch path: {path}")

        self.node_entry.delete(0, tk.END)

    def clear_tree(self):
        self.bst = BinarySearchTree()
        self.highlighted_path = []
        self.update_visualization()

    def update_visualization(self):
        self.tree_canvas.delete("all")
        self.canvas_pre.delete("all")
        self.canvas_in.delete("all")
        self.canvas_post.delete("all")

        total_nodes = self.bst.count_nodes(self.bst.root)
        tree_height = self.bst.get_height(self.bst.root)
        total_leaves = self.bst.count_leaves(self.bst.root)

        self.lbl_nodes.config(text=f"Nodes: {total_nodes}")
        self.lbl_height.config(text=f"Height: {tree_height}")
        self.lbl_leaves.config(text=f"Leaves: {total_leaves}")

        if self.bst.root is None:
            return

        canvas_width = self.tree_canvas.winfo_width()
        if canvas_width <= 1:
            canvas_width = 700

        initial_x = canvas_width // 2
        initial_y = 45
        initial_dx = canvas_width // 4

        self._draw_edges(self.bst.root, initial_x, initial_y, initial_dx, level=1)
        self._draw_nodes(self.bst.root, initial_x, initial_y, initial_dx, level=1)

        self._draw_traversal_sequence(self.canvas_pre, self.bst.preorder(self.bst.root))
        self._draw_traversal_sequence(self.canvas_in, self.bst.inorder(self.bst.root))
        self._draw_traversal_sequence(self.canvas_post, self.bst.postorder(self.bst.root))

    def _draw_edges(self, node, x, y, dx, level):
        if node is None or level >= 4:
            return

        y_next = y + 70
        dx_next = dx // 2

        if node.left:
            x_left = x - dx
            self.tree_canvas.create_line(x, y, x_left, y_next, fill=STYLE_LINE, width=2)
            self._draw_edges(node.left, x_left, y_next, dx_next, level + 1)

        if node.right:
            x_right = x + dx
            self.tree_canvas.create_line(x, y, x_right, y_next, fill=STYLE_LINE, width=2)
            self._draw_edges(node.right, x_right, y_next, dx_next, level + 1)

    def _draw_nodes(self, node, x, y, dx, level):
        if node is None or level > 4:
            return

        radius = 18
        node.x, node.y = x, y

        if node.val in self.highlighted_path:
            fill_color = STYLE_NODE_SEARCH
        elif node == self.bst.root:
            fill_color = STYLE_NODE_ROOT
        else:
            fill_color = STYLE_NODE_REGULAR

        self.tree_canvas.create_oval(
            x - radius, y - radius, x + radius, y + radius,
            fill=fill_color, outline=STYLE_TXT_MAIN, width=2
        )

        self.tree_canvas.create_text(
            x, y, text=str(node.val), font=("Segoe UI", 9, "bold"), fill=STYLE_NODE_TEXT
        )

        y_next = y + 70
        dx_next = dx // 2

        if node.left:
            self._draw_nodes(node.left, x - dx, y_next, dx_next, level + 1)
        if node.right:
            self._draw_nodes(node.right, x + dx, y_next, dx_next, level + 1)

    def _draw_traversal_sequence(self, canvas, sequence):
        if not sequence:
            return

        c_width = canvas.winfo_width()
        if c_width <= 1:
            c_width = 250

        n = len(sequence)
        r = 12
        y = 45

        margin = 25
        available_width = c_width - (margin * 2)
        spacing = available_width / max(n - 1, 1) if n > 1 else 0
        spacing = min(spacing, 32)

        start_x = (c_width - (spacing * (n - 1))) / 2 if n > 1 else c_width / 2

        for i, val in enumerate(sequence):
            x = start_x + i * spacing

            if i < n - 1:
                x_next = start_x + (i + 1) * spacing
                canvas.create_line(x, y, x_next, y, fill=STYLE_LINE, width=2)

            canvas.create_oval(
                x - r, y - r, x + r, y + r,
                fill=STYLE_NODE_TRAVERSAL, outline=STYLE_TXT_MAIN, width=1
            )
            canvas.create_text(
                x, y, text=str(val), font=("Segoe UI", 7, "bold"), fill=STYLE_NODE_TEXT
            )


# Punto de entrada directo para la integracion de la Fase 5
def abrir_fase4(ventana_padre=None):
    ventana = tk.Toplevel(ventana_padre) if ventana_padre else tk.Tk()
    BSTExplorerApp(ventana)
    if ventana_padre is None:
        ventana.mainloop()


if __name__ == "__main__":
    abrir_fase4()