from Token import Token
from AST.ExpressionNode import ExpressionNode

class BinOperationNode(ExpressionNode):
    def __init__(self, operator:Token, leftNode:ExpressionNode, rightNode:ExpressionNode) -> None:
        # super().__init__()
        self.operator:Token = operator
        self.leftNode:ExpressionNode = leftNode
        self.rightNode:ExpressionNode = rightNode