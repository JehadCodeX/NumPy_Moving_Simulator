import numpy as np
import time
import random

pos = [4, 4]

solved = False

#
# data_collect = np.array([0, 0, 0, 0, 0, 0, 0, 0, 0])
#
# data_collect2 = np.array([[0], [0], [0], [0], [0], [0], [0], [0], [0]])

test_data = np.full((9, 9), " ")

while not solved:
    print(pos)
    if pos[0] == 8:

        pos[0] = random.randint(abs(pos[0] - 1), abs(pos[0]))

    elif pos[1] == 8:
        pos[1] = random.randint(abs(pos[1] - 1), abs(pos[1]))

    else:
        pos[0] = random.randint(abs(pos[0]-1), abs(pos[0]+1))
        pos[1] = random.randint(abs(pos[1]-1), abs(pos[1]+1))

    test_data[pos[0]][pos[1]] = "X"

    time.sleep(1)
    print(test_data)
