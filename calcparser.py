import ply.yacc as yacc
from calclex import tokens, lexer

precedence = (
    ('left','PLUS','MINUS'),
    ('left','TIMES','DIVIDE'),
    ('right','UMINUS'),
)

def p_binop(p):
    '''expr : expr PLUS expr
            | expr MINUS expr
            | expr TIMES expr
            | expr DIVIDE expr'''
    if p[2] == '+':   p[0] = p[1] + p[3]
    elif p[2] == '-': p[0] = p[1] - p[3]
    elif p[2] == '*': p[0] = p[1] * p[3]
    elif p[2] == '/': p[0] = p[1] / p[3]

def p_uminus(p):
    'expr : MINUS expr %prec UMINUS'
    p[0] = -p[2]

def p_group(p):
    'expr : LPAREN expr RPAREN'
    p[0] = p[2]

def p_number(p):
    'expr : NUMBER'
    p[0] = p[1]

def p_error(p):
    if p:
        print(f"Error de sintaxis en '{p.value}'")
    else:
        print("Error de sintaxis al final de la entrada")

parser = yacc.yacc()

print("Calculadora PLY - escribe una expresion o 'salir' para terminar")
print("Ejemplo: 3 + 4 * 2")
print()

while True:
    try:
        s = input('calc > ')
    except EOFError:
        break
    if not s:
        continue
    if s.strip().lower() == 'salir':
        break
    result = parser.parse(s, lexer=lexer)
    if result is not None:
        print(f"  = {result}")