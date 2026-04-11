from logic import *

Srain = Symbol("rain") # it is raining rain
hagrid = Symbol("hagrid") # harrry visited hagrid
dumbledore = Symbol("dumbledore") #harry visited dumbledore
ron = Symbol("ron")
Sentence = And(Srain,hagrid)

print(Sentence.formula())

knowledge = And(
    Implication(Not(rain), hagrid) ,
    Or(hagrid,dumbledore),
    Not(And(hagrid,dumbledore)),
    dumbledore
    
)
 print(knowledge.formula())
