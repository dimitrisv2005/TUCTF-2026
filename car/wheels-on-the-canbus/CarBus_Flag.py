from pwn import *
import time, re

r = remote('chal.tuctf.com', 30004)
time.sleep(0.5); r.recvrepeat(1)

def cmd(c, t=0.5):
    r.sendline(c.encode())
    return r.recvrepeat(t).decode(errors='ignore')

def frames(out, rid):
    res = []
    for m in re.finditer(r'\)\s+%s\s+\[\d\]\s+((?:[0-9A-F]{2}\s?)+)' % rid, out):
        res.append(bytes.fromhex(m.group(1).replace(' ', '')))
    return res

def read_did(req, resp, did):
    cmd(f'send {req:X}#0210030000000000')
    out = cmd(f'send {req:X}#0322{did}000000')
    fr = frames(out, f'{resp:X}')
    if not fr or fr[0][0] >> 4 != 1:
        return fr
    total = ((fr[0][0] & 0xF) << 8) | fr[0][1]
    data = bytearray(fr[0][2:])
    out = cmd(f'send {req:X}#3000000000000000')   # flow control
    out += cmd('wait 300')
    for f in frames(out, f'{resp:X}'):
        if f[0] >> 4 == 2:
            data += f[1:]
    return bytes(data[:total])

d = read_did(0x7E3, 0x7EB, 'F1A0')
print(d)
print(d[3:].decode(errors='replace'))