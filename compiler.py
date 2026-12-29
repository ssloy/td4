import ast, inspect
from assembler import instruction, switches, run

def translate(statement): # one line of python -> one byte
    match statement:
        case ast.Expr(ast.Call(ast.Name("print"), [ast.Constant(n)])):
            return instruction("0", "OUT", n)
        case ast.AugAssign(ast.Name(reg), ast.Add(), ast.Constant(n)):
            return instruction(reg, reg, n)        
        case ast.Expr(ast.Call(ast.Name("print"), [ast.Name("B")])):
            return instruction("B", "OUT")        
        case _:
            raise SyntaxError(f"I do not understand: {ast.unparse(statement)}")

def compiler(function):
    tree = ast.parse(inspect.getsource(function))
    return [translate(statement) for statement in tree.body[0].body]

def hello():
    print(1)
    print(2)

switches(compiler(hello))

def count():
    B += 1
    print(B)

switches(compiler(count))

run(compiler(count), 10)
