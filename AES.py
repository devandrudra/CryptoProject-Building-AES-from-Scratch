# from galois_mult_div_inv import GaloisOperation
# a = 0b01001000
# b = 0b00000010
# m = 0x11b
# # a_int = int(a, 2)
# # b_int = int(b, 2)
# # a_bin = bin(a_int)
# # b_bin = bin(b_int)
# obj = GaloisOperation(m)
# print((obj.field_mult(a,b)))
# Ax = 0x43
# print(hex(obj.inv(Ax))) #-> 0x67
# print(obj.field_mult(Ax,0x67))
# a = 0b10011   # x^4 + x + 1
# b = 0b101    # x^2 + 1
# # print(obj.division(0,b))
# print((obj.inv_EED(0x53))) # 202 -> 0xca
# print(hex(obj.inv_EED(Ax)))

import numpy as np
from S_box import SBox
from shift_row_opr import ShiftRow

S_Box = SBox()
Sbox = S_Box.Get_s_box()

from mix_column import MixColumn
mixcolumn = MixColumn()
arr = np.array([[0x67, 0x89, 0xAB, 0xCD],
                [0xEF, 0x01, 0x23, 0x45],
                [0x67, 0x89, 0xAB, 0xCD],
                [0xEF, 0x01, 0x23, 0x45]])
mix_col_matrix = mixcolumn.get_mix_column(arr)
print(mix_col_matrix)
print(hex(int(mix_col_matrix[3,2])))

# demo = [[7,3,2,1],
#         [66,53,1,98],
#         [34,654,33, 567],
#         [5,76,12,22]]
#
# shift_row = ShiftRow()
# print(shift_row.shift_row(np.array(demo)))


