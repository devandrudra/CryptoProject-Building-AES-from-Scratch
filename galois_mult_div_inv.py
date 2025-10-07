class GaloisOperation:
    def __init__(self, m = 0x11b):
        self.m = m

    def field_mult(self, a, b):
        result = 0
        for i in range(8):
            if b & 1:
                result ^= a

            b >>= 1
            carry = a & 0x80
            a <<= 1
            if carry:
                a ^= self.m
            a &= 0xFF
        return result

    def gf_poly_mult(self, a, b):
        result = 0
        while b:
            if b & 1:
                result ^= a
            a <<= 1
            b >>= 1
        return result




    def inv(self, a):
        for i in range(1,256):
            if self.field_mult(a, i) == 1:
                return i

    def gf_poly_division(self, a, b):
        rem = a
        q = 0
        while rem != 0 and rem.bit_length() >= b.bit_length():
            degree = rem.bit_length() - b.bit_length()
            q ^= (1 << degree)
            rem ^= (b << degree)

        return q, rem

    def inv_EED(self, a):
       A = [1,0,a]
       B = [0,1,self.m]
       itr = 0
       while B[2] != 0 and itr < 50:
           q, _ = self.gf_poly_division(A[2], B[2])
           T = [A[0] ^ self.gf_poly_mult(q,B[0]), A[1] ^ self.gf_poly_mult(q,B[1]), A[2] ^ self.gf_poly_mult(q,B[2])]
           A, B = B, T
           itr += 1

       if(A[2] == 1):
            return A[0] & 0xFF
       print(A[1])
       raise ValueError("not residual!")




