class Hero:
    def __init__(self, heroName, crime):
        self.heroName = heroName
        self.crime = crime 

    def perform_ability(self):
        print(f"I'm {self.heroName}. Cease {self.crime} or face my wrath.")

minutiaeMan = Hero('Minutiae Man', 'littering') 
theGoldfish = Hero('The Goldfish', '...I forget exactly what...')

minutiaeMan.perform_ability()
theGoldfish.perform_ability()

class SlightlyMoreComplicatedHero(Hero):
    def __init__(self, heroName, crime, origin_story):
        #self.heroName = heroName
        #self.crime = crime
        super().__init__(heroName, crime) #super inherits from parent and performs the same function as the above two lines
        self.origin_story = origin_story

    def give_origin_story(self):
     print(f'I attained my superpowers after I {self.origin_story}') 

wormWoman = SlightlyMoreComplicatedHero('Worm Woman', 'composting incorrect materials', 'added radioactive materials to the compost bin')

wormWoman.perform_ability()
wormWoman.give_origin_story()



# class Airplane(Hero):

#     def __init__(self, make, model, id):
#         super().__init__(make, model)
#         self.id = id 

#     def moves(self):
#         print('Flies along...')

# class Van(Hero):
#     def moves(self):
#         print('Rumbles along...')

# class GolfCart(Hero):
#     pass

# tupelov = Airplane('Tupelov', 'TU-144', 'N-273746')
# ford = Van('Ford', 'Transit')
# golfWagon = GolfCart('Yamaha', 'GC100')

# # below replaced with loop

# # tupelov.get_make_model()
# # tupelov.moves()
# # ford.get_make_model()
# # ford.moves()
# # golfWagon.get_make_model()
# # golfWagon.moves()

# for v in (my_car, tupelov, ford, golfWagon):

#     v.get_make_model()
#     v.moves()

