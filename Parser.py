from AST.BinOperationNode import BinOperationNode
from AST.CommentNode import CommentNode
from AST.StatementsNone import StatementsNone
from AST.NumberNode import NumberNode
from AST.StringNode import StringNode
from AST.UnarOperationNode import UnarOperationNode
from AST.VariableNode import VariableNode
from AST.EmptyNode import EmptyNode
from AST.MethodNode import MethodNode
from Token import Token
from TokenType import TokenType
from TokenType import tokenTypesList
from console import *


class Parser:
    def __init__(self, tokens: Token, raw_code: str):
        self.raw_code: str = raw_code
        self.tokens: Token = tokens
        self.position: int = 0
        self.tokenPosition: int = 0
        self.string: int = 1
        self.scope: object = {}
        self.scopeLocked: object = {}

    def match(self, *expected: TokenType):
        if self.position < len(self.tokens):
            currentToken = self.tokens[self.position]
            for element in expected:
                self.tokenPosition = currentToken.position
                if element.name == currentToken.type.name:
                    self.position += 1
                    return currentToken
        return None

    def require(self, expected: TokenType):
        token = self.match(expected)
        if not token:
            error(
                'SyntaxError',
                'Ожидается ' + f'«{expected.name}»',
                self.string, self.tokenPosition, self.raw_code)
        return token

    def parsePrint(self):
        operatorPrint = self.match(tokenTypesList['Print'])
        if operatorPrint != None:
            return UnarOperationNode(operatorPrint, self.parseFormula())
        error('SyntaxError', f'Ожидается унарный оператор',
              self.string, self.tokenPosition, self.raw_code)

    def parseVariableValue(self):
        if self.match(tokenTypesList['Quote']) != None:
            textNode = self.parseVariableValue()
            self.require(tokenTypesList['Quote'])
        number = self.match(tokenTypesList['Number'])
        if number != None:
            return NumberNode(number)
        variable = self.match(tokenTypesList['Variable'])
        if variable != None:
            return VariableNode(variable)
        string = self.match(tokenTypesList['String'])
        if string != None:
            if string.text.startswith('"'):
                string.text = string.text.strip('"')
            else:
                string.text = string.text.strip('\'')
            return StringNode(string)
        comment = self.match(tokenTypesList['Comment'])
        if comment != None:
            return CommentNode(comment)
        semicolon = self.match(tokenTypesList['NewLine'])
        if semicolon != None:
            self.string += 1
            return CommentNode(semicolon)
        return None

    def parseMethod(self, name):
        self.match(tokenTypesList['Variable'])
        self.require(tokenTypesList['Round_braked_left'])
        variableList = self.parseVariableToList(False)
        self.require(tokenTypesList['Round_braked_right'])
        return MethodNode(name, variableList, '')

    def parseVariableToList(self, freedom):
        if freedom:
            variableList = []
            while self.match(tokenTypesList['Round_braked_right']) == None:
                variableNode = self.parseFormula()
                variableList.append(variableNode)
        else:
            variableList = {}
            while True:
                variableName = self.match(tokenTypesList['Variable'])
                if self.match(tokenTypesList['Comma']) == None:
                    break
                if variableName != None:
                    variableList[variableName.text] = EmptyNode()
        return variableList

    def parseParentheses(self):
        if self.match(tokenTypesList['Round_braked_left']) != None:
            node = self.parseFormula()
            self.require(tokenTypesList['Round_braked_right'])
            return node
        else:
            return self.parseVariableValue()

    def parseFormula(self):
        leftNode = self.parseParentheses()
        operator = self.match(tokenTypesList['Minus'], tokenTypesList['Plus'])
        while operator != None:
            rightNode = self.parseParentheses()
            leftNode = BinOperationNode(operator, leftNode, rightNode)
            operator = self.match(
                tokenTypesList['Minus'], tokenTypesList['Plus'])
        return leftNode

    def parseExpresion(self):
        if self.match(tokenTypesList['Print']) != None:
            self.position -= 1
            printNode = self.parsePrint()
            return printNode
        constant = self.match(tokenTypesList['ConstantMarker'])
        if constant != None:
            # self.position -= 1
            variableNode = self.parseVariableValue()
            assignOperator = self.match(tokenTypesList['Assign'])
            if assignOperator != None:
                methodOperator = self.match(tokenTypesList['Function'])
                if methodOperator != None:
                    methodNode = self.parseMethod(variableNode.variable.text)
                    binaryNode = BinOperationNode(
                        constant, variableNode, methodNode)
                    return binaryNode
                rightFormulaNode = self.parseFormula()
                binaryNode = BinOperationNode(
                    constant, variableNode, rightFormulaNode)
                return binaryNode
            error('SyntaxError', f'После переменной ожидается оператор присвоения «=»',
                  self.string, self.tokenPosition, self.raw_code)
        if self.match(tokenTypesList['Variable']) != None:
            self.position -= 1
            variableNode = self.parseVariableValue()
            assignOperator = self.match(tokenTypesList['Assign'])
            if assignOperator != None:
                methodOperator = self.match(tokenTypesList['Function'])
                if methodOperator != None:
                    methodNode = self.parseMethod(variableNode.variable.text)
                    binaryNode = BinOperationNode(
                        assignOperator, variableNode, methodNode)
                    return binaryNode
                rightFormulaNode = self.parseFormula()
                binaryNode = BinOperationNode(
                    assignOperator, variableNode, rightFormulaNode)
                return binaryNode
            error('SyntaxError', f'После переменной ожидается оператор присвоения «=»',
                  self.string, self.tokenPosition, self.raw_code)
        default = self.parseFormula()
        if default != None:
            return default
        sys.exit()

    def parseComment(self):
        quote = self.match(tokenTypesList['Quote'])
        if quote != None:
            string = self.match(tokenTypesList['Variable'])
            self.require(tokenTypesList['Quote'])
            if string != None:
                return StringNode(string)
            if string == None:
                return StringNode(Token(tokenTypesList['Variable'], '', quote.position))

    def parseCode(self):
        root = StatementsNone()
        while self.position < len(self.tokens):
            # print(self.position)
            codeStringNode = self.parseExpresion()
            # self.require(tokenTypesList['NewLine'])
            root.addNode(codeStringNode)
        return root

    def run(self, node) -> object:
        if isinstance(node, EmptyNode):
            error('ValueError', 'Данные для переменной не указаны',
                  self.string, self.tokenPosition, self.raw_code)
        if isinstance(node, CommentNode):
            return
        if isinstance(node, NumberNode):
            return int(node.number.text)
        if isinstance(node, StringNode):
            return str(node.string.text)
        if isinstance(node, MethodNode):
            return f'<Method:"{MethodNode.name.text}">'
        if isinstance(node, UnarOperationNode):
            match node.operator.type.name:
                case test if test == tokenTypesList['Print'].name:
                    print(self.run(node.operand))
                    return
        if isinstance(node, BinOperationNode):
            match node.operator.type.name:
                case test if test == tokenTypesList['Plus'].name:
                    # if type(self.run(node.leftNode)) == type(self.run(node.rightNode)):
                    if isinstance(self.run(node.leftNode), str) or isinstance(self.run(node.rightNode), str):
                        return str(self.run(node.leftNode)) + str(self.run(node.rightNode))
                    if isinstance(self.run(node.leftNode), int) and isinstance(self.run(node.rightNode), int):
                        return self.run(node.leftNode) + int(self.run(node.rightNode))
                    error(
                        'ConcatenateError', f'Вы не можете конкатенировать "{type(self.run(node.leftNode))}" с "{type(self.run(node.rightNode))}"')
                case test if test == tokenTypesList['Minus'].name:
                    return self.run(node.leftNode) - self.run(node.rightNode)
                case test if test == tokenTypesList['Assign'].name:
                    result = self.run(node.rightNode)
                    variableNode = node.leftNode
                    if not variableNode.variable.text in self.scopeLocked:
                        self.scope[variableNode.variable.text] = result
                        return result
                    error('AssignError', 'Константы нельзя переопределять',
                          self.string, self.tokenPosition, self.raw_code)
                case test if test == tokenTypesList['ConstantMarker'].name:
                    result = self.run(node.rightNode)
                    variableNode = node.leftNode
                    self.scopeLocked[variableNode.variable.text] = result
                    return result
        if isinstance(node, VariableNode):
            if node.variable.text in self.scopeLocked:
                return self.scopeLocked[node.variable.text]
            if node.variable.text in self.scope:
                return self.scope[node.variable.text]
            else:
                error('VaribleError', f'Переменная с названием {node.variable.text} не найдена',
                      self.string, self.tokenPosition, self.raw_code)
        if isinstance(node, StatementsNone):
            for codeString in node.codeStrings:
                self.run(codeString)
            return
        # error('SyntaxError', f'Неизвестная ошибка {node}',
        #         self.string, self.tokenPosition, self.raw_code)
        return ""
