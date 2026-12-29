from cpu import CPU, decoder

OPCODES = {}                                # the decoder reversed:
for opcode in range(16):                    # (source, destination, conditional) -> opcode
    source, dest = decoder(opcode, carry=0)
    conditional = decoder(opcode, carry=1) != (source, dest)
    OPCODES[source, dest, conditional] = opcode

def switches(rom):
    for block, byte in enumerate(rom):
        bits = f"{byte:08b}"[::-1]
        print(f"block {block:x}: {bits[:4]} {bits[4:]}")

def instruction(source, dest, n=0, conditional=False):
    return OPCODES[source, dest, conditional] * 16 + n

def run(rom, ticks):
    cpu = CPU(rom)
    for tick in range(ticks):
        cpu.step()
        print(f"tick {tick}: LEDs {cpu.reg['OUT']:04b}")

blink = [
    instruction("0", "OUT", 1),    # print(1)
    instruction("0", "OUT", 2),    # print(2)
    instruction("0", "PC",  0),    # go to 0
]
switches(blink)
run(blink, 16)

counter = [
    instruction("B", "B",   1),    # B += 1
    instruction("B", "OUT", 0),    # print(B)
    instruction("0", "PC",  0),    # go to 0
]
switches(counter)
run(counter, 64)
