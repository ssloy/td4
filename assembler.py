from td4 import decoder

OPCODES = {}                                # the decoder reversed:
for opcode in range(16):                    # (source, destination, conditional) -> opcode
    source, dest = decoder(opcode, carry=0)
    conditional = decoder(opcode, carry=1) != (source, dest)
    OPCODES[source, dest, conditional] = opcode
OPCODES["PC", "B", False] = OPCODES["0", "B", False]    # a return address is a number like any other

def switches(rom):
    for block, byte in enumerate(rom):
        bits = f"{byte:08b}"[::-1]
        print(f"block {block:x}: {bits[:4]} {bits[4:]}")

def instruction(source, dest, n=0, conditional=False):
    return OPCODES[source, dest, conditional] * 16 + n % 16
