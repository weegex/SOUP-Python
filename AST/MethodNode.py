from Token import Token
from AST.ExpressionNode import ExpressionNode

class MethodNode(ExpressionNode):
    def __init__(self, name:Token, variableList:ExpressionNode, code:ExpressionNode) -> None:
        self.name:Token = name
        self.variableList:ExpressionNode = variableList
        self.code:ExpressionNode = code