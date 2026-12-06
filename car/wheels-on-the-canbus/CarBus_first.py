from pwn import *
import time

r = remote('chal.tuctf.com', 30004)
time.sleep(0.5); r.recvrepeat(1)

def cmd(c, t=0.4):
    r.sendline(c.encode())
    return r.recvrepeat(t).decode(errors='ignore')

cmd('listen diag')
for req in range(0x7E0, 0x7E8):
    for data in ('0201000000000000',   # OBD supported PIDs
                 '023E000000000000',   # UDS tester present
                 '0210030000000000'):  # UDS extended session
        out = cmd(f'send {req:X}#{data}')
        print(f'--- {req:X}#{data}\n{out.strip()}')