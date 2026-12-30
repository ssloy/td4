def remove(assembly, i):                    # and correct all the addresses after the removed line
    del assembly[i]
    for j, (source, dest, n, *conditional) in enumerate(assembly):
        if "PC" in (source, dest) and n > i:
            assembly[j] = (source, dest, n - 1, *conditional)

def shorten_jumps(assembly):                # do not jump to another jump
    for i, line in enumerate(assembly):
        match line:
            case ("0", "PC", n, *conditional) if n < len(assembly): # a jump, maybe conditional...
                match assembly[n]:
                    case (source, "PC", target):                    # ...to a jump, or to a return if source is B
                        assembly[i] = (source, "PC", target, *conditional)
            case ("PC", "B", n) if n < len(assembly):               # a return address...
                match assembly[n]:
                    case ("0", "PC", target):                       # ...where there is a jump
                        assembly[i] = ("PC", "B", target)

def remove_unreachable(assembly):           # after a jump, and nobody jumps here
    for i in reversed(range(1, len(assembly))):
        targets = [n for source, dest, n, *conditional in assembly if "PC" in (source, dest)]
        match assembly[i - 1]:
            case (_, "PC", _) if i not in targets:
                remove(assembly, i)

def remove_useless_jumps(assembly):         # a jump to the next line
    for i in reversed(range(len(assembly))):
        match assembly[i]:
            case ("0", "PC", n, *conditional) if n == i + 1:
                remove(assembly, i)

def optimize(assembly):
    before = None
    while before != assembly:               # until there is nothing to improve
        before = assembly.copy()
        shorten_jumps(assembly)
        remove_unreachable(assembly)
        remove_useless_jumps(assembly)
    if len(assembly) == 17 and assembly[-1] == ("0", "PC", 0):
        assembly.pop()                      # the block 15 is followed by the block 0 anyway
