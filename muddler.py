# <object_name>[<start_index>, <stop_index>, <step>]
import random

class Muddler:

    def reverse(input):
        return input[::-1]
     
    print(reverse("blah"))

    def halve(input):
        halfwaypoint = int((len(input) / 2))
        return input[:halfwaypoint:]
    
    print(halve("coffee"))
