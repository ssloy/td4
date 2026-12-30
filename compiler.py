import ast, inspect
from assembler import instruction
from optimizer import optimize

def translate(statements, assembly):
    for statement in statements:
        match statement:
            case ast.Expr(ast.Call(ast.Name("print"), [ast.Constant(n)])):      # print(n)
                assembly.append(("0", "OUT", n))
            case ast.Expr(ast.Call(ast.Name("print"), [ast.Name("B")])):        # print(B)
                assembly.append(("B", "OUT", 0))
            case ast.AugAssign(ast.Name(reg), ast.Add(), ast.Constant(n)):      # A += n
                assembly.append((reg, reg, n))
            case ast.AugAssign(ast.Name(reg), ast.Sub(), ast.Constant(n)):      # A -= n
                assembly.append((reg, reg, -n))
            case ast.Assign([ast.Name(reg)], ast.Constant(n)):                  # A = n
                assembly.append(("0", reg, n))
            case ast.Assign([ast.Name(reg)], ast.Name("A" | "B" as source)):    # A = B
                assembly.append((source, reg, 0))
            case ast.Assign([ast.Name(reg)], ast.Call(ast.Name("input"), [])):  # A = input()
                assembly.append(("IN", reg, 0))
            case ast.While(ast.Constant(True), body):                           # while True:
                start = len(assembly)
                translate(body, assembly)
                assembly.append(("0", "PC", start))
                for block in range(start, len(assembly)):
                    if assembly[block] is None:                                 # only breaks are still empty
                        assembly[block] = ("0", "PC", len(assembly))            # backpatching
            case ast.Break():                                                   # break
                assembly.append(None)                                           # the address is not known yet
            case ast.If(ast.Name("carry"), yes, no):                            # if carry:
                hole = len(assembly)
                assembly.append(None)                                           # the address is not known yet
                translate(yes, assembly)
                end = len(assembly)
                assembly.append(None)
                assembly[hole] = ("0", "PC", len(assembly), True)               # backpatching
                translate(no, assembly)
                assembly[end] = ("0", "PC", len(assembly))
            case ast.If(ast.UnaryOp(ast.Not(), ast.Name("carry")), yes, no):    # if not carry:
                translate([ast.If(ast.Name("carry"), no, yes)], assembly)
            case _:
                raise SyntaxError(f"I do not understand: {ast.unparse(statement)}")

def compiler(function):
    tree = ast.parse(inspect.getsource(function))
    assembly = []
    translate(tree.body[0].body, assembly)
    optimize(assembly)
    if len(assembly) > 16:
        raise SyntaxError(f"{function.__name__} needs {len(assembly)} blocks, but there are only 16")
    return [instruction(*line) for line in assembly]
