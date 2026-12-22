print("Welcome to my Science Quiz!")
score = 0

answer1 = input("What is the powerhouse of the cell? ")
if answer1.lower() == "mitochondria":
    print("Correct!")
    score = score + 1
else:
    print("Oops, it is mitochondria.")

answer2 = input("What does DNA stand for? ")
if answer2.lower() == "deoxyribonucleic acid":
    print("Correct!")
    score = score + 1
else:
    print("Oops, it is deoxyribonucleic acid.")

print("You got", score, "out of 2!")

