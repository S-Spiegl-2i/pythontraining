# def favourite_things(*args):
#     for i, arg in enumerate(args):
#         print(f"{i+1}: one of my favourite things is {arg}")

# print(favourite_things('this thing', 'that thing', 'things'))   

def favourite_things(*args):
    print(f"one of my favourite things is {args[0]}")
    for arg in args:
        if arg.endswith("s"):
            if arg != args[0]:
                print(f"another of my favourite things are {arg}")
        else:
            print(f"another of my favourite things is {arg}")

favourite_things('this thing', 'that thing', 'things')

#what about plurals that don't end in s (e.g. bison, fish) and singulars that end in s (e.g. moss, this)?