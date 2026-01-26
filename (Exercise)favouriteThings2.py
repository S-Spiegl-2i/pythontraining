def favourite_things(*args):
    # print(f"one of my favourite things is {args[0]}")
    
    #     if arg.endswith("s"):
    #         if arg != args[0]:
    #             print(f"another of my favourite things are {arg}")
    #     else:
    #         print(f"another of my favourite things is {arg}")

        print(f"Here are my top three favourite things: \n First: {args[0]}\n Second: {args[1]}\n Third: {args[2]}")
        print(f"And here are some other favourite things:")
        for arg in args:
                print(arg) 
favourite_things('this thing', 'that thing', 'things', 'fourth thing', 'fifth thing')   