from galois_mult_div_inv import GaloisOperation
import numpy as np

class SBox:
    def __init__(self):
        self.S_opr = GaloisOperation()
        self.arr = np.array([i for i in range(pow(2,8))], dtype = np.int64)
        self.s_box_sequence = self.arr.reshape((16,16))
        self.s_box_inv = self.s_box_inverse(self.s_box_sequence)


    def s_box_inverse(self, arr):
        for i in range(0,16):
            for j in range(0,16):
                if i == 0 and j == 0: continue
                arr[i][j] = np.int64(self.S_opr.inv_EED(int(arr[i][j])))

        return arr


    # print(s_bax_inv)

    def affine(self, a, c = 99):
        '''new_a = ai + ai+4 + ai+5 + ai+6 + ai+7 + ci'''
        result = 0
        multi = 1
        for i in range(8):
            bit = (((a >> i) & 1) ^
                    ((a >> (i+4)%8) & 1) ^
                    ((a >> (i+5)%8) & 1) ^
                    ((a >> (i+6)%8) & 1) ^
                    ((a >> (i+7)%8) & 1) ^
                    ((c >> i) & 1))
            if bit & 1:
                result += multi
            multi *= 2
        return result


    def affine_transform_s_box(self, arr):
        for i in range(0,16):
            for j in range(0,16):
                arr[i][j] = self.affine(arr[i][j])
        return arr

    def Get_s_box(self):
        S_Box_int = self.affine_transform_s_box(self.s_box_inv)
        return S_Box_int







