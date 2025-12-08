class Instruction:
    def __init__(self, inst_type, rs1=None, rs2=None, rd=None):
        self.type = inst_type
        self.rs1 = rs1
        self.rs2 = rs2
        self.rd = rd