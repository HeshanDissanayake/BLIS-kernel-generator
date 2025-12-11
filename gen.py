import numpy as np
from instruction import Instruction 
from regblock import Regblock   
from template import asm
import time


# flags
SANITISE_REGISTER = True # set to ture if exra register accessses need to be translated to aliased pointer accessses



BLOCK_M = 8
BLOCK_N = 8


START_REG = 1
REG_B_START = 0
REG_C_START = REG_B_START + BLOCK_N  # C starts after B

a = np.zeros((BLOCK_M, 1), dtype=int) -1
b = np.zeros((1, BLOCK_N), dtype=int) -1
c = np.zeros((BLOCK_M, BLOCK_N), dtype=int) -1
temp = None

# dtype size
DTYPE_SIZE = 8  # assuming double precision (8 bytes)


# register pointers
P1 = 28
P2 = 29

# register allocation
regblock_a = Regblock("A", START_REG, 1)
regblock_temp = Regblock("t", regblock_a.end, 1)
regblock_b = Regblock("B", regblock_temp.end, BLOCK_N)
regblock_c = Regblock("C", regblock_b.end, BLOCK_M * BLOCK_N)

#instruction queue
instructions = []
instructions_reset_C = []
instructions_store_C = []

def mac(inst, i_a, j_b ):
    if  a[i_a][0] == -1:
        a[i_a][0] = regblock_a.allocate()
        instructions.append(Instruction("LOAD", rd=a[i_a][0], rs1="%0", imm=i_a*DTYPE_SIZE))

    # b[0][j_b] = regblock_b.allocate()

    mul = Instruction("fmul.d", rs1=a[i_a][0], rs2=b[0][j_b], rd=temp)
    add = Instruction("fadd.d", rs1=temp, rs2=c[i_a][j_b], rd=c[i_a][j_b])

    instructions.append(mul)
    instructions.append(add)

def reset_n_store_C():
    instructions_reset_C.append(Instruction("POINTER", rd=P2, rs1=regblock_c.start))
    instructions_store_C.append(Instruction("POINTER", rd=P2, rs1=regblock_c.start))


    for m in range(BLOCK_M):
        for n in range(BLOCK_N):
            c[m][n] = regblock_c.allocate()
            # instructions_reset_C.append(Instruction("STATIC", inst = f"fmv.d.x  f{c[m][n]}, x0"))
            # instructions_store_C.append(Instruction("STATIC", inst = f"fsd f{c[m][n]}, {(n)*DTYPE_SIZE}(%{m})"))

            instructions_reset_C.append(Instruction("STATIC", inst = f"fmv.d.x  f29, x0"))
            instructions_store_C.append(Instruction("STATIC", inst = f"fsd f29, {(n)*DTYPE_SIZE}(%{m})"))



def sanitise(instructions_set):
    # poitner sanitization to translate the extra regsiter accessses to the aliased pointer
    for inst in instructions_set:
        if not SANITISE_REGISTER:
            break
        if inst.type != "POINTER":  
            if inst.rs1 is not None and not isinstance(inst.rs1, str):
                if regblock_b.start <= inst.rs1 <= regblock.end:
                    inst.rs1 = P1
                elif regblock_c.start <= inst.rs1 <= regblock_b.end:
                    inst.rs1 = P2
            if inst.rs2 is not None and not isinstance(inst.rs2, str):
                if regblock_b.start <= inst.rs2 <= regblock_b.start:
                    inst.rs2 = P1
                elif regblock_c.start <= inst.rs2 <= regblock_c.end:
                    inst.rs2 = P2
            if inst.rd is not None and not isinstance(inst.rd, str):
                if regblock_b.start <= inst.rd <= regblock_b.end:
                    inst.rd = P1
                elif regblock_c.start <= inst.rd <= regblock_c.end :
                    inst.rd = P2



# generate instructions   

# reset the pointer of the C matrix
instructions.append(Instruction("POINTER", rd=P1, rs1=regblock_b.start))
instructions.append(Instruction("POINTER", rd=P2, rs1=regblock_c.start))

reset_n_store_C()
temp = regblock_temp.allocate()

for m in range(BLOCK_M):
    regblock_a.reset()
    # load elements from B in the first run
    if m==0:
        for n in range(BLOCK_N):
            b[0][n] = regblock_b.allocate()
            instructions.append(Instruction("LOAD", rd=b[0][n], rs1="%1", imm=n*DTYPE_SIZE))
   
    instructions.append(Instruction("POINTER", rd=P1, rs1=REG_B_START))
    for n in range(BLOCK_N):
        mac("__", m, n)


sanitise(instructions)


# cobbbering does not work yet
reset_c = {"insts":"", "clob":set()}
for inst in instructions_reset_C:
    # reset_c["clob"] = reset_c["clob"].union(inst.get_registers())
    reset_c["insts"] = reset_c["insts"] + inst.to_string() + '\n'


body = {"insts":"", "clob":set()}
for inst in instructions:
    body["insts"] = body["insts"] + inst.to_string() + '\n'

store_c = {"insts":"", "clob":set()}
for inst in instructions_store_C:
    store_c["insts"] = store_c["insts"] + inst.to_string() + '\n'


file = open("asm.s", "w")
file.write(asm(reset_c["insts"], list(reset_c["clob"])))

file.write("\n\n\n\n")
file.write(asm(body["insts"], list(body["clob"])))

file.write("\n\n\n\n")
file.write(asm(store_c["insts"], list(store_c["clob"])))
