#meant to find the offset to the return address on the stack for the vulnerable function in review_intake.c
from pwn import *

io = process('./review_intake')
gdb.attach(io, gdbscript='continue')  # GDB will pop up and automatically continue
io.sendline(cyclic(200))
io.interactive()

core = io.corefile
offset = cyclic_find(core.read(core.rsp, 8))  # Read 8 bytes directly and pass to cyclic_find