import termcolor

from logic import *

alice = Symbol("AliceSuspect")
bob = Symbol("BobSuspect")
carol = Symbol("CarolSuspect")
Suspects = [alice, bob, carol]

office = Symbol("office")
garage = Symbol("garage")
basement = Symbol("basement")
Rooms = [office, garage, basement]

poison = Symbol("poison")
rope = Symbol("rope")
candlestick = Symbol("candlestick")
Weapons = [poison, rope, candlestick]

symbols = Suspects + Rooms + Weapons

def check_knowledge(knowledge):
    for symbol in symbols:
        if model_check(knowledge, symbol):
            termcolor.cprint(f"{symbol}: YES", "green")
        elif not model_check(knowledge, Not(symbol)):
            print(f"{symbol}: MAYBE")

knowledge = And(
    Or(alice, bob, carol),
    Or(office, garage, basement),
    Or(poison, rope, candlestick)
)

knowledge.add(And(
    Not(alice), Not(office), Not(poison)
))

knowledge.add(Or(
    Not(bob), Not(garage), Not(rope)
))

knowledge.add(Not(candlestick))
knowledge.add(Not(basement))

check_knowledge(knowledge)