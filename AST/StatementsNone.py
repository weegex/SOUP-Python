from AST.ExpressionNode import ExpressionNode

class StatementsNone(ExpressionNode):
    def __init__(self) -> None:
        self.codeStrings:ExpressionNode = []
        
    def addNode(self, node:ExpressionNode):
        self.codeStrings.append(node)
