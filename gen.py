import numpy as np
from instruction import Instruction 

BLOCK_M = 3
BLOCK_N = 4


REG_B_START = 32
REG_C_START = REG_B_START

a = np.zeros((BLOCK_M, 1))
b = np.zeros((1, BLOCK_N))
c = np.zeros((BLOCK_M, BLOCK_N))


# register allocation
regblock_a = 15
regblock_b = [i for i in range(REG_B_START+BLOCK_N, REG_B_START, -1)]
regblock_c = [i for i in range(REG_C_START+BLOCK_M*BLOCK_N, REG_C_START, -1)]


#instruction

def mac(inst, i_a, j_b ):
   
    if not a[i_a][0] :
        print("load A", i_a, 0)
        a[i_a][0] = 15

    if not b[0][j_b] :
        print("load B", 0, j_b)
        b[0][j_b] = regblock_b.pop()

    # if not c[i_a][j_b] :
    #     print("load C", i_a, j_b)
    #     c[i_a][j_b] = regblock_c.pop()

    print("mac C[%d][%d] = A[%d][%d] * B[%d][%d] ---- C:reg_%d A:reg_%d: B:reg_%d: " % (i_a, j_b, i_a, 0, 0, j_b, c[i_a][j_b], a[i_a][0], b[0][j_b] ))

    
for m in range(BLOCK_M):
    for n in range(BLOCK_N):
        mac("__", m, n)

