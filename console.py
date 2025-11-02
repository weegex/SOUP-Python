import sys
import re
from xmlrpc.client import boolean

from colorama import init
from colorama import Fore, Back, Style
from datetime import datetime
init()

def get_time():
    time = datetime.now()
    hour = str(time.hour)
    minute = str(time.minute)
    if len(minute) == 1:
        minute = '0' + minute
    return hour + ':' + minute

def log(text):
    print(f'{Style.DIM}{Fore.CYAN}[{get_time()}]{Fore.RESET}{Style.RESET_ALL} {text}')

def success(text):
    print(f'    {Style.DIM}{Fore.LIGHTGREEN_EX}[{get_time()}] {text}{Fore.RESET}{Style.RESET_ALL}')
    
def get_caret(line, position):
    cursor = ' ' * (position) + '^'
    cursor = cursor[-len(line):]
    return cursor
    
def error_render(string:int, position, line):
    if isinstance(string, int) and string == 0:
        return
    elif isinstance(string, int) and string != 0:
        cursor = get_caret(line, position)
        print(line)
        print(cursor)
        print()
    else:
        raise Exception('')

def error(type, text, string=0, position=0, code=''):
    # error_render(string, position, line)
    # text = text.format(line=string, caret=len(get_caret(line, position)))
    print(f'{Style.DIM}{Fore.LIGHTRED_EX}[{get_time()}]{Fore.RESET}{Style.RESET_ALL} {type} [line:{string}]: {text}')
    if string != 0:
        line = code.split('\n')[string-1]
        print(f'{Style.DIM}{Fore.LIGHTRED_EX}[Error value]{Fore.RESET}{Style.RESET_ALL} {line}')
        cursor = ' ' * (position) + '^'
        cursor = cursor[-len(line):]
        print(f'             {cursor}')
    sys.exit()
