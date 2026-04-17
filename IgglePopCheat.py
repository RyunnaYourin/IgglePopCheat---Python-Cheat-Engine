# Youtube: @HCKaito_iZumiXD
# IgglePopCheat
import pymem

mem = pymem.Pymem("IgglePop.exe")
module = pymem.process.module_from_name(mem.process_handle,
    "IgglePop.exe").lpBaseOfDll

Address = module + 0x00149BE8

Offset = [0x14C, 0x4, 0xC, 0x118, 0xD8, 0x120, 0x14]

def Pointer_Address(base, offset):
    base_address = mem.read_int(base)

    for offsets in offset[:-1]:
        base_address = mem.read_int(base_address + offsets)
    
    return base_address + offset[-1]

value = Pointer_Address(Address, Offset)
print(f"[+] Resurrection Value: {mem.read_int(value)}")

hackres = int(input("[+] How Much You Want? <example: 999> "))
mem.write_int(value, hackres)