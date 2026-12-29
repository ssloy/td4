import ast, inspect
from assembler import instruction, switches, run

def translate(statements, assembly):
    for statement in statements:
        match statement:
            case ast.Expr(ast.Call(ast.Name("print"), [ast.Constant(n)])):
                assembly.append(("0", "OUT", n))
            case ast.Expr(ast.Call(ast.Name("print"), [ast.Name("B")])):
                assembly.append(("B", "OUT", 0))
            case ast.AugAssign(ast.Name(reg), ast.Add(), ast.Constant(n)):
                assembly.append((reg, reg, n))
            case ast.AugAssign(ast.Name(reg), ast.Sub(), ast.Constant(n)):
                assembly.append((reg, reg, -n))
            case ast.Assign([ast.Name(reg)], ast.Constant(n)):
                assembly.append(("0", reg, n))
            case ast.Assign([ast.Name(reg)], ast.Name("A" | "B" as source)):
                assembly.append((source, reg, 0))
            case ast.Assign([ast.Name(reg)], ast.Call(ast.Name("input"), [])):
                assembly.append(("IN", reg, 0))
            case ast.While(ast.Constant(True), body):
                start = len(assembly)
                translate(body, assembly)
                assembly.append(("0", "PC", start))
                for block in range(start, len(assembly)):
                    if assembly[block] == "break":
                        assembly[block] = ("0", "PC", len(assembly))
            case ast.Break():
                assembly.append("break")             # the loop will replace it with a jump
            case ast.If(ast.Name("carry"), body, []):
                hole = len(assembly)
                assembly.append(None)
                translate(body, assembly)
                assembly[hole] = ("0", "PC", len(assembly), True)
            case ast.If(ast.Name("carry"), yes, no):
                hole = len(assembly)
                assembly.append(None)
                translate(yes, assembly)
                end = len(assembly)
                assembly.append(None)
                assembly[hole] = ("0", "PC", len(assembly), True)
                translate(no, assembly)
                assembly[end] = ("0", "PC", len(assembly))
            case ast.If(ast.UnaryOp(ast.Not(), ast.Name("carry")), yes, no):
                translate([ast.If(ast.Name("carry"), no, yes)], assembly)
            case _:
                raise SyntaxError(f"I do not understand: {ast.unparse(statement)}")

def compiler(function):
    tree = ast.parse(inspect.getsource(function))
    assembly = []
    translate(tree.body[0].body, assembly)
    if len(assembly) > 16:
        raise SyntaxError(f"{function.__name__} needs {len(assembly)} blocks, but there are only 16")
    return [instruction(*line) for line in assembly]

def hello():
    print(1)
    print(2)

switches(compiler(hello))

def count():
    B += 1
    print(B)

switches(compiler(count))

run(compiler(count), 10)

def blink():
    while True:
        print(1)
        print(2)

switches(compiler(blink))
run(compiler(blink), 6)

def lighthouse():
    while True:
        B += 1
        if carry:
            print(15)
            print(0)

switches(compiler(lighthouse))

def slow_lighthouse():
    while True:
        B += 1
        if carry:
            print(15)
        else:
            print(0)

switches(compiler(slow_lighthouse))

def nim():
    while True:
        B = 12
        while True:
            print(B)            # show the pile
            while True:         # wait for your move
                A = input()
                A -= 1
                if carry:
                    break
            while True:         # wait until the switches are back to 0
                A = input()
                A -= 1
                if not carry:
                    break
            B -= 4              # your move and mine
            A = B
            A -= 1
            if not carry:       # the pile is empty: I win
                break
        print(15)

switches(compiler(nim))
