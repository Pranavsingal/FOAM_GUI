from .node import Node
import yaml


def create_tree(root_value):
    """Creates a new binary tree with a root node."""
    return Node(root_value)


def add_node_by_path(root, path, value):
    """
    Adds a node to the binary tree based on a path string (e.g., "L", "RR").
    'L' means go left, 'R' means go right.
    """
    current = root
    # Traverse until the last character of the path
    for char in path[:-1]:
        if char == "L":
            if current.left is None:
                current.left = Node(None)  # Create intermediate placeholder if needed
            current = current.left
        elif char == "R":
            if current.right is None:
                current.right = Node(None)
            current = current.right

    # Set the final node
    last_char = path[-1]
    if last_char == "L":
        current.left = Node(value)
    elif last_char == "R":
        current.right = Node(value)


def print_tree(node, prefix="", is_left=None):
    """
    Prints the tree in the format shown in the screening task.
    """
    if node is None:
        return

    if is_left is None:
        print(f"Root:{node.value}")
    else:
        direction = "L" if is_left else "R"
        print(f"{prefix}{direction}---{node.value}")

    # Prepare prefix for children
    new_prefix = prefix

    # Recursively print children
    if node.left or node.right:
        print_tree(node.left, new_prefix, True)
        print_tree(node.right, new_prefix, False)


def delete_tree(node):
    """Deletes the entire tree by clearing references."""
    if node:
        delete_tree(node.left)
        delete_tree(node.right)
        node.left = None
        node.right = None
        node.value = None


def edit_node_value(node, new_value):
    """Edits the value of a specific node."""
    if node:
        node.value = new_value


import yaml  # <--- Make sure to add this at the top!


# ... (keep your existing code here) ...

def build_tree_from_yaml(file_path):
    """
    Parses a YAML file and generates a tree.
    Expected format:
    value: 10
    left:
        value: 5
    right:
        value: 15
    """
    with open(file_path, 'r') as file:
        data = yaml.safe_load(file)

    return _dict_to_node(data)


def _dict_to_node(data):
    """Helper to convert dictionary to Node recursively."""
    if not data or 'value' not in data:
        return None

    node = Node(data['value'])

    if 'left' in data:
        node.left = _dict_to_node(data['left'])
    if 'right' in data:
        node.right = _dict_to_node(data['right'])

    return node


def tree_to_yaml(node, file_path):
    """Writes the binary tree data into a YAML file."""
    data = _node_to_dict(node)
    with open(file_path, 'w') as file:
        yaml.dump(data, file, default_flow_style=False, sort_keys=False)


def _node_to_dict(node):
    """Helper to convert Node to dictionary recursively."""
    if not node:
        return None

    result = {'value': node.value}

    if node.left:
        result['left'] = _node_to_dict(node.left)

    if node.right:
        result['right'] = _node_to_dict(node.right)

    return result