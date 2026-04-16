from logic import *

rain = Symbol("rain")
hagrid = Symbol("hagrid")
dumbledore = Symbol("dumbledore")
snape = Symbol("snape")

knowledge = And(
    # At least one
    Or(hagrid, dumbledore, snape),

    # At most one
    Not(And(hagrid, dumbledore)),
    Not(And(hagrid, snape)),
    Not(And(dumbledore, snape)),

    # Rules
    Implication(Not(rain), hagrid),
    Implication(rain, Not(snape)),

    # Fact
    snape
)

symbols = [rain, hagrid, dumbledore, snape]

for symbol in symbols:
    if model_check(knowledge, symbol):
        print(f"{symbol}: YES")
    elif model_check(knowledge, Not(symbol)):
        print(f"{symbol}: NO")
    else:
        print(f"{symbol}: MAYBE")