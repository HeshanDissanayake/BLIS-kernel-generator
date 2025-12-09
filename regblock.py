class Regblock:
    def __init__(self, name, start, size):
        self.name = name
        self.start = start
        self.size = size
        self.regblock = [i for i in range(start+size, start, -1)]

    def allocate(self):
        return self.regblock.pop()

    def reset(self):
        self.regblock = [i for i in range(self.start+self.size, self.start, -1)]    
    
    def free(self, reg):
        if reg not in self.regblock:
            self.regblock.append(reg)
        else:
            raise ValueError("Register already free")