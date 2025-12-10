def asm(body, clobber_regs):

    # regs = 
    string = f""" __asm__ volatile ( 
{body}
             :
             :
             : 
             );"""
    return string