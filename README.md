# A python compiler for TD4

TD4 is a 4-bit computer that you can solder yourself: two variables, four LEDs, and 16 bytes of memory made of DIP switches.
This is a tiny optimizing compiler for it, written from scratch in [this series of articles](https://haqr.eu/strange/td4/).

While programming a computer in machine codes can be instructive, for many people it is also a barrier, and python syntax is much more accessible, and this is why I made this compiler.

## Nim

There are 12 stones on the table, you and the computer take one, two or three of them in turn, and the one who takes the last stone wins.
This program takes all the 16 bytes:

```python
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
```

Click on the picture to see it running on the real hardware:

[![The game of Nim running on TD4](https://haqr.eu/strange/td4/optimizer/nim.jpg)](https://youtu.be/3AaY6gXOdpI)

## Traffic light

Subroutines work as well, even if TD4 has no instructions for them:

```python
def traffic_light():
    def wait(A=15):             # count down from A to zero
        while True:
            A -= 1
            if not carry:       # below zero: time is up, and A is 15 again
                return

    while True:
        print(0b001)            # green
        wait()
        print(0b010)            # yellow
        wait(4)
        print(0b100)            # red
        wait()
        print(0b110)            # red and yellow
        wait(4)
```

![A traffic light running on TD4](https://haqr.eu/strange/td4/subroutines/traffic.gif)

## How to use it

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
| `td4.py`       | a simulator of the computer                           |
| `assembler.py` | from assembly to switches                             |
| `compiler.py`  | from python to assembly                               |
| `optimizer.py` | makes the programs shorter                            |
| `demos.py`     | Nim, a traffic light, a lighthouse, FizzBuzz and more |

Run `python3 demos.py` to compile all the demos, you need python 3.10 or newer.
The switches are for the [MuseLab v1.3 kit](https://github.com/wuxx/TD4-4BIT-CPU).
