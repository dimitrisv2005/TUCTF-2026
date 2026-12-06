from pwn import *
import codecs, string, time

MORSE = {
    '.-':'A','-...':'B','-.-.':'C','-..':'D','.':'E','..-.':'F','--.':'G',
    '....':'H','..':'I','.---':'J','-.-':'K','.-..':'L','--':'M','-.':'N',
    '---':'O','.--.':'P','--.-':'Q','.-.':'R','...':'S','-':'T','..-':'U',
    '...-':'V','.--':'W','-..-':'X','-.--':'Y','--..':'Z',
}
ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def md(s): return ''.join(MORSE.get(c, '?') for c in s.split())

def untranspose(s, width=3):
    n = len(s)
    lens = [(n - i + width - 1) // width for i in range(width)]
    cols, p = [], 0
    for l in lens:
        cols.append(s[p:p+l]); p += l
    out = []
    for i in range(lens[0]):
        for c in cols:
            if i < len(c):
                out.append(c[i])
    return out if isinstance(s, list) else ''.join(out)

def unsub(t, cipher): return ''.join(ALPHA[cipher.index(c)] for c in t)
def rot13(t): return codecs.encode(t, 'rot_13')
def vig(t, key="SKYBOAT"):
    return ''.join(chr((ord(c)-65-(ord(key[i % len(key)])-65)) % 26 + 65) for i, c in enumerate(t))

def connect(tries=30):
    for _ in range(tries):
        try:
            return remote("chal.tuctf.com", 30002, timeout=10, level="error")
        except Exception:
            time.sleep(3)
    raise SystemExit("server not reachable")

# ---- Level 7 table (built from separate probe connections) ----
def probe(letter):
    r = connect()
    r.recvuntil(b"What level?"); r.sendline(b"7")
    r.recvuntil(b"Give me text:"); r.sendline((letter*24).encode())
    line = r.recvline(timeout=5).decode().strip()
    while "encrypted is" not in line:
        line = r.recvline(timeout=5).decode().strip()
    r.close()
    return untranspose(line.split("encrypted is")[1].split())[:8]

inv7 = [dict() for _ in range(8)]
for ch in string.ascii_lowercase:
    for pos, tok in enumerate(probe(ch)):
        inv7[pos][tok] = ch.upper()
    print("probed", ch)

def solve7(tail):
    toks = untranspose(tail.split())
    return ''.join(inv7[i % 8][t] for i, t in enumerate(toks))

SOLVERS = {
    0: lambda t: md(t),
    1: lambda t: rot13(md(t)),
    2: lambda t: untranspose(md(t)),
    3: lambda t: unsub(md(t), "TAILORBCDEFGHJKMNPQSUVWXYZ"),
    4: lambda t: rot13(untranspose(md(t))),
    5: lambda t: vig(md(t)),
    6: lambda t: unsub(untranspose(md(t)), "WORLDABCEFGHIJKMNPQSTUVXYZ"),
    7: solve7,
}

# ---- play all levels in ONE connection ----
r = connect()
for lvl in range(8):
    r.recvuntil(b"What level?")
    r.sendline(str(lvl).encode())
    r.recvuntil(b"Give me text:")
    r.sendline(b"test")
    while True:
        line = r.recvline(timeout=10).decode(errors="replace").strip()
        if not line:
            continue
        if line.startswith("Decrypt"):
            r.sendline(SOLVERS[lvl](line[len("Decrypt"):].strip()).encode())
        elif line.startswith("Congratulations"):
            print(line)
            break
        elif "Too slow" in line or "Wrong" in line:
            print("failed on level", lvl, ":", line)
            raise SystemExit
print(r.recvall(timeout=10).decode(errors="replace"))