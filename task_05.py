import uuid
import heapq

import networkx as nx
import matplotlib.pyplot as plt
from typing import Optional



class Node:
    def __init__(self, key, color="skyblue"):
        self.left: Optional['Node'] = None
        self.right: Optional['Node'] = None
        self.val = key
        self.color = color# Додатковий аргумент для зберігання кольору вузла
        self.id = str(uuid.uuid4())# Унікальний ідентифікатор для кожного вузла


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)# Використання id та збереження значення вузла
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            l = add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            r = add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root, colors=None):
    tree = nx.DiGraph()
    if tree_root is None:
        return
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    # Accept either a mapping {node_id: color} or a sequence of colors
    if colors is None:
        colors_list = [node[1]['color'] for node in tree.nodes(data=True)]
    elif isinstance(colors, dict):
        colors_list = [colors.get(node_id, data['color']) for node_id, data in tree.nodes(data=True)]
    else:
        colors_list = list(colors)

    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}  # Використовуйте значення вузла для міток

    plt.figure(figsize=(8, 5))
    
    nx.draw_networkx_edges(tree, pos=pos, edge_color='gray', arrows=False)
    nx.draw(tree, pos=pos, labels=labels, node_size=2500, node_color=colors_list, arrowstyle='-')
    plt.show()
    
    
def build_heap_tree(heap, index=0):
    if index < len(heap):
        node = Node(heap[index])
        node.left = build_heap_tree(heap, 2 * index + 1)
        node.right = build_heap_tree(heap, 2 * index + 2)
        return node
    return None


def generate_color(step, total_steps):
    base_color = "#1296F0"
    if total_steps <= 1:
        return base_color

    # normalize and parse hex (support #RGB and #RRGGBB)
    h = base_color.lstrip('#')
    if len(h) == 3:
        h = ''.join(ch * 2 for ch in h)
    r = int(h[0:2], 16)
    g = int(h[2:4], 16)
    b = int(h[4:6], 16)

    # t in [0,1] де 0 -> darkest, 1 -> lightest
    t = 0 if total_steps == 1 else (step / (total_steps - 1))

    # перехід від темного до світлого кольору
    dark = (int(r * 0.5), int(g * 0.5), int(b * 0.5))
    light = (int(r + (255 - r) * 0.5), int(g + (255 - g) * 0.5), int(b + (255 - b) * 0.5))

    new_r = int(dark[0] * (1 - t) + light[0] * t)
    new_g = int(dark[1] * (1 - t) + light[1] * t)
    new_b = int(dark[2] * (1 - t) + light[2] * t)

    return "#{:02X}{:02X}{:02X}".format(new_r, new_g, new_b)

def dfs(root, total_steps):
    visited = set()
    stack = [root]  # (вузол, крок обходу)
    colors = {}
    step = 0
    while stack:
        if step >= total_steps:
            break
        current_node = stack.pop()
        if current_node and current_node.id not in visited:
            visited.add(current_node.id)
            current_node.color = generate_color(step, total_steps)  # Зміна кольору вузла
            colors[current_node.id] = current_node.color
            
            # Додаємо праву дитину перед лівою, щоб обійти в глибину
            stack.append(current_node.right)
            stack.append(current_node.left)
            
            step += 1
    return colors
            
def bfs(root, total_steps):
    visited = set()
    queue = [root]  # (вузол, крок обходу)
    colors = {}
    step = 0
    
    while queue:
        if step >= total_steps:
            break
        current_node = queue.pop(0)
        if current_node and current_node.id not in visited:
            visited.add(current_node.id)
            current_node.color = generate_color(step, total_steps)  # Зміна кольору вузла
            colors[current_node.id] = current_node.color
            
            # Додаємо ліву дитину перед правою, щоб обійти в ширину
            queue.append(current_node.left)
            queue.append(current_node.right)
            
            step += 1
    return colors

def count_nodes(node):
    if node is None:
        return 0
    return 1 + count_nodes(node.left) + count_nodes(node.right)


if __name__ == "__main__":
    heap_list = [4, 10, 3, 5, 1, 2]
    heapq.heapify(heap_list)  # Створення мін-купи з масиву
    
    # Відображення дерева
    root = build_heap_tree(heap_list)
    
    total_steps = count_nodes(root)
    
    dfs_colors = dfs(root, total_steps)
    draw_tree(root, dfs_colors)  # Візуалізація після DFS
    
    bfs_colors = bfs(root, total_steps)
    draw_tree(root, bfs_colors)  # Візуалізація після BFS
