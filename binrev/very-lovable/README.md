# very lovable

**Category:** binrev (reverse engineering)
**Flag:** `TUCTF{wh4t_4_l0v31y_d4y_4863456}`

A Windows `.exe` ([`very-loveable.exe`](very-loveable.exe)) that asks for a 32-character printable flag and validates it. The title ("made with love" / LÖVE) is a hint toward LuaJIT.

## How it works ([`analysis.png`](analysis.png))

1. **Packer.** The `.exe` is packed with a custom packer (header `RORAPACK`, sections `.orca0` / `.orca1`), obfuscated, no imports. Run it in the **speakeasy** Windows emulator and dump memory once it reaches the first console read — by then the real program is unpacked.
2. **The program.** A text app wanting a 32-char flag. The check mixes the input as eight 32-bit words with an add-rotate-xor round, `t = rol(a+b, k)` giving `(t, t^b)`:
   - pass 1 pairs words (0,1),(2,4)… with `k=5`
   - pass 2 pairs words (0,2),(1,3),(4,6),(5,7) with `k=11`

   The round sits behind a small VM, so run it in an emulator to confirm.
3. **LuaJIT chunk.** The result is handed to an embedded **LuaJIT** bytecode chunk (LÖVE runs on LuaJIT). Two extra protections:
   - **Shuffled opcodes** — the table is shuffled with an xorshift generator seeded `0x137c591d`; rebuild the table and write a small disassembler.
   - **Encrypted strings** — each string is XORed with a keystream seeded from `(index+1)*0x9E3779B9 ^ K ^ len`. Decrypted, the strings are `string`, `byte`, `bit`, `bor`, `bxor`, `lshift`, `rol`, `tobit` — a tiny stack-machine program and the 32-byte target.
4. **The Lua check.** The stack-machine program `01 02 04 03 11 05 06 02 07 08` is the same round again with `k=17`, applied to word pairs `(j, j+4)`, then compared with the target.

## Solving

Every round is invertible: `b = x ^ y`, then `a = ror(x, k) - b`. Apply the inverses in reverse order (`k=17`, then `k=11`, then `k=5`) to the target to recover the 32-byte flag.

```flag
TUCTF{wh4t_4_l0v31y_d4y_4863456}
```

## Lesson

Layered protections (custom packer → add-rotate-xor VM → shuffled-opcode LuaJIT with encrypted strings) look scary, but each layer is reversible. Unpack with an emulator, rebuild the opcode table, decrypt the strings, and invert the rounds in reverse order — don't brute-force, undo.
