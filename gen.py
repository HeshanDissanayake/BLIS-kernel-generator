import numpy as np
from instruction import Instruction 
from regblock import Regblock   
from pointer import Pointer
import time

BLOCK_M = 10
BLOCK_N = 10

REG_B_START = 32
REG_C_START = REG_B_START

a = np.zeros((BLOCK_M, 1), dtype=int)
b = np.zeros((1, BLOCK_N), dtype=int)
c = np.zeros((BLOCK_M, BLOCK_N), dtype=int)


# register allocation
regblock_a = 15
regblock_b = Regblock("B", REG_B_START, BLOCK_N)

regblock_c = Regblock("C", REG_C_START, BLOCK_M * BLOCK_N)
regblock_temp = 16

#instruction queue
instructions = []


def mac(inst, i_a, j_b ):
   
    if not a[i_a][0] :
        print("load A", i_a, 0)
        a[i_a][0] = regblock_a
        instructions.append(Instruction("LOAD", rd=a[i_a][0]))

    if not b[0][j_b] :
        print("load B", 0, j_b)
        b[0][j_b] = regblock_b.allocate()
        instructions.append(Instruction("LOAD", rd=b[0][j_b] ))

    if not c[i_a][j_b] :
        # print("load C", i_a, j_b)
        c[i_a][j_b] = regblock_c.allocate()



    mul = Instruction("mul", rs1=a[i_a][0], rs2=b[0][j_b], rd=regblock_temp)
    add = Instruction("add", rs1=regblock_temp, rs2=c[i_a][j_b], rd=c[i_a][j_b])

    instructions.append(mul)
    instructions.append(add)

    # print("mac C[%d][%d] = A[%d][%d] * B[%d][%d] ---- C:reg_%d A:reg_%d: B:reg_%d: " % (i_a, j_b, i_a, 0, 0, j_b, c[i_a][j_b], a[i_a][0], b[0][j_b] ))


def insert_pointers():
    
    for idx, inst in enumerate(instructions):
        unique_regs = list(inst.unique_regs)
        # create new poitners
        if len(unique_regs) == 0:
            print("No registers in instruction:", inst.to_string())
            exit(0)

        print()
        print(unique_regs, inst.to_string())
        print("active pointers", [f"l:{pointer.lifetime}, reg:{pointer.cur_register}" for pointer in Pointer.active_pointers])
       
        for pointer in list(Pointer.active_pointers):
            pointer.age()

        for reg in unique_regs:
            reused = False
            print("reg", reg, end="")
            for pointer in list(Pointer.active_pointers):
                if pointer.cur_register + 1 == reg:
                    print("-> reuse", reg, pointer.cur_register)
                    pointer.increment()
                    reused = True
                    break
                elif pointer.start_register <= reg <= pointer.cur_register:
                    # print("retire", reg, pointer.start_register, pointer.cur_register)
                    print("--> retire")
                    pointer.retire()
                    break
            if not reused:
                print("-> new pointer", reg)
                pointer = Pointer(f"ptr_reg_{reg}", idx, reg, lifetime=50)   

       
            # time.sleep(1)
            # if reg not in Pointer.active_pointers:
            #     pointer = Pointer(f"ptr_reg_{reg}", idx, reg, lifetime=5)



# generate instructions   
for m in range(BLOCK_M):
    for n in range(BLOCK_N):
        mac("__", m, n)



Pointer("P1", 0, 0, 4)
insert_pointers()

