import os

os.system('cls')


chessboard = [[" " for _ in range(8)] for _ in range(8)]
print("—" * 30)
for row in chessboard:
    print(" | ".join(row))
    print("—" * 30)

    