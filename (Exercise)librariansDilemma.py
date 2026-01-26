chapters = [
     "Down the Rabbit-Hole",
    "The Pool of Tears",
    "A Caucus-Race and a Long Tale",
    "The Rabbit Sends in a Little Bill",
    "Advice from a Caterpillar"
]

# original 
# #i = 1
# for chapter in chapters:
#     i+=1
#     print(f"{i}: {chapter}")


#based my solution off the following
# for i, chapter in enumerate(chapters,1):
#     chapters[i-1] = chapter.upper()
#     print(f'{i}: {chapters[i-1]}')

 #what does the [i-1] do? removing it makes no difference

#my solution
for i, chapter in enumerate(chapters,1):
    chapters = chapter
    print(f'{i}: {chapters}')

#given solution
# for i, chapter in enumerate(chapters, start=1):
#     print(f"{i}: {chapter}")
   

secret_message = "3LAigf7eq 5fhiOnpdDs2 Ra6 nwUalyo.9"
message = ""
for index, char in enumerate(secret_message):
     if index % 2:
         message += char

print(message)



    


    