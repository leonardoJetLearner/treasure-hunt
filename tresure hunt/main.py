import random

grid = []
def make_grid():
    for a in range (5):
        row = []
        for b in range (5):
            row.append("*")
        grid.append(row)
    for c in grid:
        print(" ".join(c))

def place_treasure():
    treasureRow = random.randint(0,4)
    treasurecolum = random.randint(0,4)
    return treasureRow, treasurecolum

def main():
    print("Welcome to the treasure hunt game! ")
    print("You have to guess where the treasure is in the grid")
    make_grid()
    num1 = input("What row do you want to guess the treasure is? ")
    num2 = input("What colum do you want to guess the treasure is? ")

    TRow,Tcolum = place_treasure()

    if TRow == num1 and Tcolum == num2:
        print("You got the area correct in ")

main()
