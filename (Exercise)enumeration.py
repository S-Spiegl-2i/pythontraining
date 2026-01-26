chapters = ["Chapter one",
            "Chapter two",
            "Chapter three"]

for i, chapter in enumerate(chapters,1):
    chapters[i-1] = chapter.upper()
    print(f'{i}: {chapters[i-1]}')
    