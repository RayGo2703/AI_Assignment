import os
import math
from graphviz import Digraph

# Adjust if Graphviz is installed elsewhere
os.environ["PATH"] += os.pathsep + r"C:\Program Files (x86)\Graphviz\bin"


class VisualTreeNode:
    """
    Represents a node in the game tree.
    """

    def __init__(self, name, value=None, is_max=True):
        self.name = name
        self.value = value
        self.is_max = is_max
        self.children = []

        # Visualization tracking
        self.visited = False
        self.final_alpha = -math.inf
        self.final_beta = math.inf

    def add_child(self, child_node):
        self.children.append(child_node)


def alpha_beta_visual(node, alpha, beta, is_maximizing, pruned_edges):
    """
    Alpha-Beta pruning with tracking information for visualization.
    """

    node.visited = True

    # Leaf node
    if not node.children:
        node.final_alpha = alpha
        node.final_beta = beta
        return node.value

    if is_maximizing:

        best_val = -math.inf

        for i, child in enumerate(node.children):

            value = alpha_beta_visual(
                child,
                alpha,
                beta,
                False,
                pruned_edges
            )

            best_val = max(best_val, value)
            alpha = max(alpha, best_val)

            # Alpha-Beta Pruning
            if beta <= alpha:

                for sibling in node.children[i + 1:]:
                    pruned_edges.append((node.name, sibling.name))

                break

        node.value = best_val
        node.final_alpha = alpha
        node.final_beta = beta

        return best_val

    else:

        best_val = math.inf

        for i, child in enumerate(node.children):

            value = alpha_beta_visual(
                child,
                alpha,
                beta,
                True,
                pruned_edges
            )

            best_val = min(best_val, value)
            beta = min(beta, best_val)

            # Alpha-Beta Pruning
            if beta <= alpha:

                for sibling in node.children[i + 1:]:
                    pruned_edges.append((node.name, sibling.name))

                break

        node.value = best_val
        node.final_alpha = alpha
        node.final_beta = beta

        return best_val


def build_graphviz_tree(node, graph, pruned_edges):
    """
    Build Graphviz visualization recursively.
    """

    alpha_str = (
        "-∞"
        if node.final_alpha == -math.inf
        else str(node.final_alpha)
    )

    beta_str = (
        "∞"
        if node.final_beta == math.inf
        else str(node.final_beta)
    )

    # Leaf Nodes
    if not node.children:

        graph.node(
            node.name,
            label=f"{node.name}\nValue: {node.value}",
            shape="box",
            style="filled",
            fillcolor="lightyellow"
        )

    else:

        node_type = "MAX" if node.is_max else "MIN"

        label = (
            f"{node.name}\n"
            f"({node_type})\n"
            f"Val: {node.value}\n"
            f"α:{alpha_str} | β:{beta_str}"
        )

        graph.node(
            node.name,
            label=label,
            shape="triangle" if node.is_max else "invtriangle",
            style="filled",
            fillcolor="lightblue" if node.is_max else "lightpink"
        )

    for child in node.children:

        build_graphviz_tree(child, graph, pruned_edges)

        if (node.name, child.name) in pruned_edges:

            graph.edge(
                node.name,
                child.name,
                style="dashed",
                color="gray",
                label="PRUNED"
            )

        else:

            graph.edge(
                node.name,
                child.name,
                style="solid"
            )


def main():

    # Root
    root = VisualTreeNode("Root", is_max=True)

    # Level 1
    b1 = VisualTreeNode("B1", is_max=False)
    b2 = VisualTreeNode("B2", is_max=False)

    root.add_child(b1)
    root.add_child(b2)

    # Level 2
    c1 = VisualTreeNode("C1", is_max=True)
    c2 = VisualTreeNode("C2", is_max=True)
    c3 = VisualTreeNode("C3", is_max=True)
    c4 = VisualTreeNode("C4", is_max=True)

    b1.add_child(c1)
    b1.add_child(c2)

    b2.add_child(c3)
    b2.add_child(c4)

    # Leaves
    c1.add_child(VisualTreeNode("L1", value=5))
    c1.add_child(VisualTreeNode("L2", value=7))

    c2.add_child(VisualTreeNode("L3", value=8))
    c2.add_child(VisualTreeNode("L4", value=12))

    c3.add_child(VisualTreeNode("L5", value=1))
    c3.add_child(VisualTreeNode("L6", value=3))

    c4.add_child(VisualTreeNode("L7", value=0))
    c4.add_child(VisualTreeNode("L8", value=2))

    pruned_edges = []

    print("Executing Alpha-Beta Pruning...")

    optimal_value = alpha_beta_visual(
        root,
        -math.inf,
        math.inf,
        True,
        pruned_edges
    )

    print(f"Optimal Value = {optimal_value}")
    print(f"Pruned Edges = {pruned_edges}")

    dot = Digraph("AlphaBetaTree")
    dot.attr(rankdir="TB")

    build_graphviz_tree(
        root,
        dot,
        pruned_edges
    )

    output_file = "alpha_beta_tree"

    dot.render(
        output_file,
        format="png",
        cleanup=True
    )

    print(f"Visualization saved as {output_file}.png")


if __name__ == "__main__":
    main()