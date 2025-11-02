import sys
import time

from console import *
from Lexer import Lexer
from Parser import Parser

# print(sys.argv)
def main():
    if len(sys.argv) == 2:
        with open(sys.argv[1]) as file:
            code = file.read()
            
        start = time.time()

        lexer = Lexer(code)

        success('Лексический анализ')
        lexer.lexAnalysis()

        # for token in lexer.tokenList:
        #     print(str(token.type.name) + ': ' + str(token.text))
            
        parser = Parser(lexer.tokenList, lexer.code)

        success('Сборка корневой ноды')
        rootNode = parser.parseCode()
        # print(rootNode.codeStrings)

        print()
        parser.run(rootNode)
        
        end = time.time()
        print()
        success('Время выполнения: ' + str(round(end-start, 3)))
    else:
        error('RunError', 'Неуказан файл для обработки')
        
if __name__ == '__main__':
    main()
