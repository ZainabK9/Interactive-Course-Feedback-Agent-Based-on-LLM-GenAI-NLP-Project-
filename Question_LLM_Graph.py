from pydantic import BaseModel, Field
from graphviz import Digraph
from textwrap import wrap as twrap

def wrap(s, w = 20):
    """Wrap text to a given width"""
    return "\n".join(twrap(s, w))

class ChatGraph(BaseModel):
    """Stores the full graph for a given conversation"""
    nodes: list["ChatNode"]
    start_node: str = Field(description="Label of the node to begin from")

    def write_json(self, path: str):
        with open(path, "w") as f:
            f.write(self.model_dump_json(indent=2))

    @classmethod
    def read_json(cls, path: str):
        with open(path, "r") as f:
            return cls.model_validate_json(f.read())

    def visualize(self, render: bool = False):
        """Visualise the graph using graphviz"""
        dot = Digraph(graph_attr={"rankdir": "LR"})
        for node in self.nodes:
            src = node.node_label
            dot.node(src, wrap(node.instructions, 20))
            for rc in node.response_categories:
                dot.edge(src, rc.goto, wrap(rc.description, 20))
        if render:
            dot.render(view=True, format="svg")
        return dot

class ChatNode(BaseModel):
    """Individual nodes"""
    node_label: str = Field(description="A unique, informative ID for this node")
    instructions: str = Field(
        description=(
            "Instructions for the chatbot loosely outlining what it should say at this step. "
            "The chatbot will use these instructions plus background knowledge about the user to personalise its actual message."
        )
    )
    response_categories: list["ChatResponseCategory"] = Field(
        description="A list of possible categories of user responses"
    )

class ChatResponseCategory(BaseModel):
    """A possible classification for the user's message"""
    description: str = Field(description="A clear description of the category")
    label: str = Field(description="A simple, unambiguous label for this response category")
    goto: str = Field(description="The label of the ChatNode to go to if this response is given")
