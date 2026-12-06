# Never Ending Crypto: Forever

**Category:** crypto
**Flag:** `TUCTF{w0w_wh4t_4_g4m3_0f_n3c}`

```
nc chal.tuctf.com 30002
```

## The challenge

The server runs a little RPG with 8 levels (0–7). You pick a level and then:

1. It asks `Give me text:` — you type anything, and it prints `TEXT encrypted is <morse code>`. That's a free **encryption oracle**.
2. It then spams `Decrypt <morse code>` at you. You must send back the plain word within a few seconds or you get `Too slow!`. About 30 rounds per level.
3. After the last round: `Congratulations! You beat Level N!`

The time limit is the whole point — by hand you lose instantly, so it has to be scripted. The "key" looks random because it's a new random word every round; that's not a bug, just fresh words.

## The main trick: chosen-plaintext

Since the server encrypts whatever I send, I feed it inputs that expose the cipher and read the result *after* decoding the Morse (every level starts with Morse, the real cipher sits on top):

- `aaaaaaaaaaaa` → repeating pattern reveals a Vigenère key
- `abcdefghijklmnopqrstuvwxyz` → shows substitution / keyword alphabets
- `abcdefghijkl` → shows transposition width
- a single letter moving by 13 → ROT13

## Level by level

| Lvl | Layer(s) on top of Morse | Key / note |
|---|---|---|
| 0 | none | plain Morse |
| 1 | ROT13 | `TEST → GRFG` |
| 2 | columnar transposition, width 3 | `abcdefg → ADGBECF` |
| 3 | keyword substitution | key `TAILOR` |
| 4 | ROT13 + transposition | undo transposition, then ROT13 |
| 5 | Vigenère | key `SKYBOAT` (all-`a` input prints the key) |
| 6 | keyword substitution + transposition | key `WORLD`, substitute then transpose |
| 7 | position table (period 8) + transposition | don't guess — build a table from the oracle |

Decode order is always the **reverse** of the server's order.

## The dead ends

- Level 4 looked like an affine cipher because single letters only showed ROT13 (`A→N`, `T→G`) — the transposition only appears on longer words. Testing with several inputs killed that theory.
- Level 7's Morse contained symbols outside A–Z (`----`, `---.`, `.-.-`, `..--`) and I couldn't guess the keys. So I stopped guessing: send each letter `X` 24 times (24 is divisible by both 3 and 8), undo the width-3 transposition, and the result repeats every 8 symbols — that gives `X`'s output at positions 0–7. Compare Morse **tokens**, not decoded letters, because of the extra symbols.
- A blank line from the server made my first loop quit early. Skip empty lines; only stop when the socket closes.

## Solver

The helper functions and the per-level solvers are in [`NECRYPTO.py`](NECRYPTO.py). Core idea for one round:

```python
r.recvuntil(b"Decrypt")
token = r.recvline().strip()
r.sendline(SOLVERS[level](token).encode())
```

Play levels 0–7 and the server coughs up the flag.

```flag
TUCTF{w0w_wh4t_4_g4m3_0f_n3c}
```

## Lessons

- Never trust a theory from one sample — test all-same letters, the alphabet, and `abcdefghijkl`.
- If the answer isn't a real English word, the decoder is wrong — assert against a known pair so a bad decoder fails locally, not live.
- For the hard level, build a lookup table from the oracle instead of guessing keys.
