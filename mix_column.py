import numpy as np
from galois_mult_div_inv import GaloisOperation
class MixColumn:
    def __init__(self):
        self.mix_col_opr = GaloisOperation()
        self.m = 0x11b
        self.mix_col_matrix = np.array([[2,3,1,1],
                                        [1,2,3,1],
                                        [1,1,2,3],
                                        [3,1,1,2]])
        self.final_matrix = np.empty((4,4), dtype = np.uint8)

    def mat_mult(self, arr):
        for i in range(4):
            for j in range(4):
                result = 0
                for k in range(4):
                    result ^= self.mix_col_opr.field_mult(self.mix_col_matrix[i][k], arr[k][j])
                self.final_matrix[i][j] = int(result)
        return self.final_matrix

    def get_mix_column(self, arr):
        return self.mat_mult(arr)
