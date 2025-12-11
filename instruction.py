class Instruction:
    def __init__(self, inst_type, dtype = "f", inst=None, rs1=None, rs2=None, rd=None, imm=None):
        self.type = inst_type
        self.dtype = dtype # 'f' for float, 'x' for integer
        self.inst = inst
        self.rs1 = rs1
        self.rs2 = rs2
        self.rd = rd
        self.imm = imm

        self.unique_regs = set()

        if self.rs1 is not None:
            self.unique_regs.add(self.rs1)
        
        if self.rs2 is not None:
            self.unique_regs.add(self.rs2)
        
        if self.rd is not None:     
            self.unique_regs.add(self.rd)

    def get_registers(self):
        regs = set()
        for reg in self.unique_regs:
            regs.add(self.dtype + reg)

        return regs

    def to_string(self):
        
        if self.type == "POINTER":
            return "\"regsw_c x0, 0(x0)\\n\"" # temporaraly dummy pointers are added
            return f"\n\"regsw_c x1, {self.rs1}(f{self.rd})\\n\""

        if self.type == "STATIC":
            return "\""+self.inst + "\\n\""

        if self.imm == None:
            return f"\"{self.type} f{self.rd}, f{self.rs1}, f{self.rs2}\\n\""

        if self.type == "LOAD":
            return f"\"fld f{self.rd}, {self.imm}({self.rs1})\\n\""


        return "no translation available"    

        