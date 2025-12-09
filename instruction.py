class Instruction:
    def __init__(self, inst_type, rs1=None, rs2=None, rd=None):
        self.type = inst_type
        self.rs1 = rs1
        self.rs2 = rs2
        self.rd = rd

        self.unique_regs = set()

        if self.rs1 is not None:
            self.unique_regs.add(self.rs1)
        
        if self.rs2 is not None:
            self.unique_regs.add(self.rs2)
        
        if self.rd is not None:     
            self.unique_regs.add(self.rd)
            

    def to_string(self):
        return f"{self.type} x{self.rd}, x{self.rs1}, x{self.rs2}"
        