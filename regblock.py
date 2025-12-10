class Regblock:
    def __init__(self, name, start, size):
        self.name = name
        self.start = start
        self.end = start + size 
        self.size = size
        self.regblock = [i for i in range(start+size-1, start-1, -1)]
        print(self.regblock)

    def allocate(self):
        # print("trying to allocate", self.name, self.regblock)
        return self.regblock.pop()

    def reset(self):
        self.regblock = [i for i in range(self.start+self.size-1, self.start-1, -1)]    
        # print("reset", self.regblock)

    def free(self, reg):
        if reg not in self.regblock:
            self.regblock.append(reg)
        else:
            raise ValueError("Register already free")