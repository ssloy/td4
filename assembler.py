from td4 import TD4, decoder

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
    return OPCODES[source, dest, conditional] * 16 + n % 16

def run(rom, ticks):
    computer = TD4(rom)
    for tick in range(ticks):
        computer.step()
        print(f"tick {tick}: LEDs {computer.reg['OUT']:04b}")
