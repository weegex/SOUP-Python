from collections import OrderedDict
from numba import int32, float32
from numba.experimental import jitclass
from numba import types

# @jitclass([('name', types.unicode_type), ('regex', types.unicode_type)])


class TokenType:
    def __init__(self, name: str, regex: str):
        self.name: str = name
        self.regex: str = regex


tokenTypesList = {
    'Number': TokenType('Number', '[0-9]*'),
    'Print': TokenType('Print', 'print'),
    'Log': TokenType('Log', 'log'),
    'ConstantMarker': TokenType('const', 'const'),
    'Function': TokenType('Function', '(function|func)'),
    'Comma': TokenType('Comma', ','),
    'String': TokenType('String', '(".*"|\'.*\')'),
    'Comment': TokenType('Comment', '//.+//'),
    'Variable': TokenType('Variable Name', '[A-Za-zА-Яа-яЁё][A-Za-zА-Яа-яЁё0-9]*'),
    'NewLine': TokenType('NewLine', '[\n]'),
    'Space': TokenType('Space', '\s+'),
    'Assign': TokenType('=', '='),
    'Plus': TokenType('+', '\+'),
    'Minus': TokenType('-', '-'),
    'Multiply': TokenType('*', '\*'),
    'Divide': TokenType('/', '/'),
    'Round_braked_left': TokenType('(', '\('),
    'Round_braked_right': TokenType(')', '\)'),
    'Quote': TokenType('"|\'', '("|\')')
}
