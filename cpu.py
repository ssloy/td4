def decoder(opcode, carry):
    d7, d6, d5, d4 = opcode // 8, opcode // 4 % 2, opcode // 2 % 2, opcode % 2
    source = ("A", "B", "IN", "0")[2 * d5 + (d4 or d7)]
    dest   = ("A", "B", "OUT", "PC")[2 * d7 + d6]
    if dest == "PC" and carry and not d4:
        dest = None
    return source, dest

def selector(source, a, b, in_port):
    return {"A": a, "B": b, "IN": in_port, "0": 0}[source]

def adder(x, y):
    return (x + y) % 16, (x + y) // 16

class CPU:
    def __init__(self, rom):
        self.rom = rom
        self.reset()

    def reset(self):
        self.reg = {"A": 0, "B": 0, "OUT": 0, "PC": 0}
        self.carry = 0

    def step(self, in_port=0):
        reg = self.reg
        byte = self.rom[reg["PC"]]
        opcode, n = byte // 16, byte % 16

        source, dest = decoder(opcode, self.carry)
        data = selector(source, reg["A"], reg["B"], in_port)
        result, self.carry = adder(data, n)

        reg["PC"] = (reg["PC"] + 1) % 16    # the PC counts by itself...
        if dest:
            reg[dest] = result              # ...unless it is rewritten by a jump

rom = [
    0b0101_0001,    # 0: B += 1
    0b1001_0000,    # 1: print(B)
    0b1111_0000,    # 2: go to 0
]

cpu = CPU(rom)
for tick in range(64):
    cpu.step()
    print(f"tick {tick}: LEDs {cpu.reg['OUT']:04b}")
