with open("down_the_rabbit-hole.txt", "r", encoding="utf-8") as file:

    line_number = 1
    for line in file:
        print(f"Line {line_number}: {line.strip()}")
        line_number +=1

#my solution

for line_number, line in enumerate(file, 1):
    print(f'Line {line_number}: {line.strip()}')

#given solution




    


    