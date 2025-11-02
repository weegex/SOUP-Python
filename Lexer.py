import re
from turtle import position
from unittest import result

from Token import Token
from console import *
from TokenType import tokenTypesList


class Lexer:
    def __init__(self, code: str):
        self.code: str = code
        self.position: int = 0
        self.string: int = 0
        self.tokenList: Token = []

    def filter_tokens(self, in_token):
        if in_token.type.name != tokenTypesList['Space'].name:
            return True
        else:
            return False

    def lexAnalysis(self):
        while self.nextToken():
            pass
        self.tokenList = list(filter(self.filter_tokens, self.tokenList))
        return self.tokenList

    def nextToken(self):
        if self.position >= len(self.code):
            return False
        for tokenType in tokenTypesList.values():
            regex = r'^{tokenType}'.format(tokenType=tokenType.regex)
            result = re.match(regex, self.code[self.position:])
            if result and result[0]:
                token = Token(tokenType, result[0], self.position)
                self.position += len(result[0])
                # print(token.type.name + ": " + token.text)
                self.tokenList.append(token)
                return True
        error('SyntaxError', f'Неизвестная лексема на позиции {self.position}')
