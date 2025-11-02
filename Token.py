from TokenType import TokenType
from numba.experimental import jitclass
from numba import types, typeof

# @jitclass([('type', typeof(TokenType)), ('text', types.unicode_type), ('position', types.int32)])


class Token:
    def __init__(self, type, text: str, position: int):
        self.type: TokenType = type
        self.text: int = text
        self.position: int = position
