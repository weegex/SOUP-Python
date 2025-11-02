from AST.ExpressionNode import ExpressionNode
from Token import Token

class UnarOperationNode:
    def __init__(self, operator:Token, operand:ExpressionNode) -> None:
        self.operator:Token = operator
        self.operand:ExpressionNode = operand