import numpy as np
import argparse
from instruction import Instruction 
from regblock import Regblock   
import template 
import time

parser = argparse.ArgumentParser(description="BLIS kernel generator")
parser.add_argument("--mr", type=int, required=True, help="Register block size M (MR)")
parser.add_argument("--nr", type=int, required=True, help="Register block size N (NR)")
parser.add_argument("--out", type=str, default=".", help="Output directory for the generated file")
args = parser.parse_args()

# flags
SANITISE_REGISTER = True # set to ture if exra register accessses need to be translated to aliased pointer accessses


BLOCK_M = args.mr
BLOCK_N = args.nr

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
instructions_load_a = []
instructions_load_b = []

instructions_reset_C = []
instructions_store_C = []

def mac(inst, i_a, j_b ):
    if  a[i_a][0] == -1:
        a[i_a][0] = regblock_a.allocate()
        instructions_load_a.append(Instruction("LOAD", rd=a[i_a][0], rs1="%0", imm=i_a*DTYPE_SIZE))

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

            instructions_reset_C.append(Instruction("STATIC", inst = f"fld f29, {(n)*DTYPE_SIZE}(%{m})"))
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
                inst.rs1 = inst.rs1 % 32
            if inst.rs2 is not None and not isinstance(inst.rs2, str):
                if regblock_b.start <= inst.rs2 <= regblock_b.start:
                    inst.rs2 = P1
                elif regblock_c.start <= inst.rs2 <= regblock_c.end:
                    inst.rs2 = P2
                inst.rs2 = inst.rs2 % 32
            if inst.rd is not None and not isinstance(inst.rd, str):
                if regblock_b.start <= inst.rd <= regblock_b.end:
                    inst.rd = P1
                elif regblock_c.start <= inst.rd <= regblock_c.end :
                    inst.rd = P2
                inst.rd = inst.rd % 32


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
            instructions_load_b.append(Instruction("LOAD", rd=b[0][n], rs1="%1", imm=n*DTYPE_SIZE))
   
    instructions.append(Instruction("POINTER", rd=P1, rs1=REG_B_START))
    for n in range(BLOCK_N):
        mac("__", m, n)


sanitise(instructions)

sanitise(instructions_load_a)
sanitise(instructions_load_b)


# cobbbering does not work yet
reset_c = {"insts":"", "clob":set()}
for inst in instructions_reset_C:
    # reset_c["clob"] = reset_c["clob"].union(inst.get_registers())
    reset_c["insts"] = reset_c["insts"] + inst.to_string() + '\n'

load_a = {"insts":"", "clob":set()}
for inst in instructions_load_a:
    # reset_c["clob"] = reset_c["clob"].union(inst.get_registers())
    load_a["insts"] = load_a["insts"] + inst.to_string() + '\n'

load_b = {"insts":"", "clob":set()}
for inst in instructions_load_b:
    # reset_c["clob"] = reset_c["clob"].union(inst.get_registers())
    load_b["insts"] = load_b["insts"] + inst.to_string() + '\n'

body = {"insts":"", "clob":set()}
for inst in instructions:
    body["insts"] = body["insts"] + inst.to_string() + '\n'

store_c = {"insts":"", "clob":set()}
for inst in instructions_store_C:
    store_c["insts"] = store_c["insts"] + inst.to_string() + '\n'


import os
os.makedirs(args.out, exist_ok=True)
file = open(os.path.join(args.out, f"bli_dgemm_regsw_{BLOCK_M}x{BLOCK_N}.c"), "w")

# make this pattern "r"(C+rs_c*0),"r"(C+rs_c), "r"(C+rs_c*2), "r"(C+rs_c*3) 
arg = ""
for i in range(BLOCK_M):
    arg = arg + f'"r"(C+rs_c*{i}), '
arg = arg.rstrip(", ") 


#C loading
load_c = template.asm_body(reset_c["insts"], arg)
body = template.asm_body(load_a["insts"] +"\n\n" + load_b["insts"] +"\n\n" + body["insts"], '"r"(a), "r"(b)')
save_c = template.asm_body(store_c["insts"], arg)

final_kernel = template.gen_file(mr=BLOCK_M, nr=BLOCK_N, load_c=load_c, compute=body, save_c=save_c)

file.write(final_kernel)