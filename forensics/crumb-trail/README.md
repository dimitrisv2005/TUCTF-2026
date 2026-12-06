# Crumb Trail

**Category:** forensics / crypto
**Flag:** `TUCTF{H0p3_y0u_l1ke_d3bug_P13}`

An archive ([`logged.zip`](logged.zip)) with a `debug.log` and an encrypted `flag.enc`. The log is the "crumb trail" that reveals how the key was made.

## What we had

- `debug.log`: a known plaintext → ciphertext pair, `AES(TESTTESTTESTTEST) = 0f04be8032d87f4b4084e12b2c82300c`.
- `flag.enc`: 32 bytes (two AES blocks), encrypted.

## First idea — and why it failed

A known-plaintext/ciphertext pair does **not** break AES; the cipher is secure, you can't recover the key from one pair. The weakness has to be in **how the key was made**, not in AES.

## Checking the obvious first

I tested the pair as an oracle: for a candidate key, encrypt `TESTTESTTESTTEST` and compare to `0f04be...300c`. I tried trivial/derived keys (zeros, `TESTTEST...` as the key, repeated bytes, simple transforms of the plaintext). None matched — so the key isn't a plain constant.

## The weak key: small seed

The most common bad practice is deriving a 128-bit key from a **small seed** — e.g. `hash(small_number)` or a PRNG with a small seed. That makes the logged pair a perfect validator. Brute-force `n`:

```python
from hashlib import md5
from Crypto.Cipher import AES
ct = bytes.fromhex("0f04be8032d87f4b4084e12b2c82300c")
for n in range(3_000_000):
    key = md5(str(n).encode()).digest()          # 16 bytes
    if AES.new(key, AES.MODE_ECB).encrypt(b"TESTTESTTESTTEST") == ct:
        print(n, key.hex()); break
```

(I ran `sha256(str(n))[:16]`, `sha256(str(n))` and a few PRNG seeds in parallel to cover variants.) The right `n` gave `key = 51e9f0091724d432ed4980b7e5f152b8`, which encrypts `TEST...` to exactly the logged ciphertext.

## Decrypt the flag

AES-ECB-decrypt `flag.enc` with that key:

```
TUCTF{H0p3_y0u_l1ke_d3bug_P13}\x02\x02
```

The `\x02\x02` is PKCS#7 padding (2 bytes), so the flag is 30 bytes — strip it ([`solve.png`](solve.png)).

```flag
TUCTF{H0p3_y0u_l1ke_d3bug_P13}
```

## Lesson

I didn't "break AES" — I exploited that the key came from a tiny keyspace, and the debug log handed me a way to verify which seed it was. That's the crumb trail.
