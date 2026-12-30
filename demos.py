from assembler import switches
from compiler import compiler
from td4 import run

def blink():
    while True:
        print(1)
        print(2)

def count():
    while True:
        B += 1
        print(B)

def lighthouse():
    while True:
        B += 1
        if carry:
            print(15)
            print(0)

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

def div3():
    while True:
        A = input()
        B = 0
        while True:             # how many times can we subtract 3?
            A -= 3
            if not carry:
                break
            B += 1
        print(B)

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

def fizzbuzz():                     # left LEDs: fizz, right LEDs: buzz
    while True:
        A += 1
        if carry:                   # a multiple of 3
            A = 13
            B += 1
            if carry:               # and of 5 as well
                B = 11
                print(0b1111)
            else:
                print(0b1100)
        else:
            B += 1
            if carry:               # a multiple of 5
                B = 11
                print(0b0011)
            else:
                print(0b0000)

for demo in blink, count, lighthouse, traffic_light, div3, nim, fizzbuzz:
    print(demo.__name__)
    switches(compiler(demo))

run(compiler(blink), 6)
run(compiler(div3), 13, keyboard=7)
