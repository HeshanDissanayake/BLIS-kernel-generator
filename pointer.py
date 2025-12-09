class Pointer:

    matured_pointers = []
    active_pointers = set()

    def __init__(self, name, start_inst, start_register, lifetime):
        self.name = name
        self.active = True
        self.start_inst = start_inst
        self.start_register = start_register
        self.lifetime = lifetime
        self.occurances = 0
        self.cur_register = start_register 

        Pointer.active_pointers.add(self)

    def increment(self):
        # Pointer.active_pointers.remove(self.cur_register)

        self.lifetime += 1
        self.cur_register += 1
        self.occurances += 1
        # Pointer.active_pointers.add(self.cur_register)

    def age(self):
        self.lifetime -= 1
        if self.lifetime == 0:
            if self.occurances > 3:
                self.retire()
            else:
                self.destroy()
    
    def retire(self):
        
        self.active = False
        if self.occurances > 3:
            Pointer.active_pointers.remove(self)
            Pointer.matured_pointers.append(self)
        else:
            self.destroy()
            
    def destroy(self):
        Pointer.active_pointers.remove(self)
        del self

    
    @classmethod
    def check_register(cls, reg):
        with cls.active_pointers:
            return any(obj.register == reg for obj in cls.shared_objs)