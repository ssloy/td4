# A python compiler for TD4

TD4 is a 4-bit computer that you can solder yourself: two variables, four LEDs, and 16 bytes of memory made of DIP switches.
This is a tiny optimizing compiler for it, written from scratch in [this series of articles](https://haqr.eu/strange/td4/).

Give it a python function, and it will tell you how to set the switches:

```python
from assembler import switches
from compiler import compiler

def blink():
    while True:
        print(1)
        print(2)

switches(compiler(blink))
```

```
block 0: 1000 1101
block 1: 0100 1101
block 2: 0000 1111
```

| File           | What is inside                                        |
|:---------------|:------------------------------------------------------|
| `cpu.py`       | a simulator of the computer                           |
| `assembler.py` | from assembly to switches                             |
| `compiler.py`  | from python to assembly                               |
| `optimizer.py` | makes the programs shorter                            |
| `demos.py`     | blinking LEDs, lighthouses, the game of Nim, FizzBuzz |

Run `python3 demos.py` to compile all the demos, you need python 3.10 or newer.
The switches are for the [MuseLab v1.3 kit](https://github.com/wuxx/TD4-4BIT-CPU).
