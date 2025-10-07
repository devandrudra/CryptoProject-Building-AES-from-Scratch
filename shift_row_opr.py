import numpy as np
class ShiftRow:
    def __init__(self):
        self.arr = np.empty((4,4))

    def shift_row(self, arr):
        for i in range(0,4):
            for j in range(0,4):
                self.arr[i][j] = arr[i][(j+i)%4]
        return self.arr
