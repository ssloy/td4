import ast, inspect
from assembler import instruction, switches, run

def translate(statements, rom):
    for statement in statements:
        match statement:
            case ast.Expr(ast.Call(ast.Name("print"), [ast.Constant(n)])):
                rom.append(instruction("0", "OUT", n))
            case ast.Expr(ast.Call(ast.Name("print"), [ast.Name("B")])):
                rom.append(instruction("B", "OUT"))
            case ast.AugAssign(ast.Name(reg), ast.Add(), ast.Constant(n)):
                rom.append(instruction(reg, reg, n))
            case ast.AugAssign(ast.Name(reg), ast.Sub(), ast.Constant(n)):
                rom.append(instruction(reg, reg, -n))
            case ast.Assign([ast.Name(reg)], ast.Constant(n)):
                rom.append(instruction("0", reg, n))
            case ast.Assign([ast.Name(reg)], ast.Name("A" | "B" as source)):
                rom.append(instruction(source, reg))
            case ast.Assign([ast.Name(reg)], ast.Call(ast.Name("input"), [])):
                rom.append(instruction("IN", reg))
            case ast.While(ast.Constant(True), body):
                start = len(rom)
                translate(body, rom)
                rom.append(instruction("0", "PC", start))
                for block in range(start, len(rom)):
                    if rom[block] == "break":
                        rom[block] = instruction("0", "PC", len(rom))
            case ast.Break():
                rom.append("break")             # the loop will replace it with a jump
            case ast.If(ast.Name("carry"), body, []):
                hole = len(rom)
                rom.append(None)
                translate(body, rom)
                rom[hole] = instruction("0", "PC", len(rom), conditional=True)
            case ast.If(ast.Name("carry"), yes, no):
                hole = len(rom)
                rom.append(None)
                translate(yes, rom)
                end = len(rom)
                rom.append(None)
                rom[hole] = instruction("0", "PC", len(rom), conditional=True)
                translate(no, rom)
                rom[end] = instruction("0", "PC", len(rom))
            case ast.If(ast.UnaryOp(ast.Not(), ast.Name("carry")), yes, no):
                translate([ast.If(ast.Name("carry"), no, yes)], rom)
            case _:
                raise SyntaxError(f"I do not understand: {ast.unparse(statement)}")

def compiler(function):
    tree = ast.parse(inspect.getsource(function))
    rom = []
    translate(tree.body[0].body, rom)
    if len(rom) > 16:
        raise SyntaxError(f"{function.__name__} needs {len(rom)} blocks, but there are only 16")
    return rom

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
