# faulty archive

**Category:** forensics / crypto
**Flag:** `TUCTF{W@tch_Out_f0r_Th3_Backup}`

A `archive.zip` ([`archive.zip`](archive.zip)) whose local file headers report `csize = 0 / usize = 0` (the "faulty" part — sizes live in data descriptors). `unzip` still extracts it fine:

```
archive/archive.b64
archive/flag.enc
archive/portal.log
archive/public.pem
```

## What's inside

- `public.pem` — an RSA public key: a big modulus `n` and `e = 65537`.
- `flag.enc` — a long decimal integer: the RSA ciphertext.
- `portal.log` — backup-service log. A `[DEBUG] payload=...` line is base64 that decodes to **another** RSA key:

```
n=5900229145584336417381921112387591327299...9549 1
e=65537
```

So we have two moduli: the "current" one in `public.pem`, and a "legacy" one retained in the log "for audit purposes" (the log even says `key-archive-03` got an audit exception).

## The attack: shared prime (common factor)

Two RSA moduli that were generated carelessly can share a prime. If `gcd(n1, n2) ≠ 1`, that GCD *is* a prime factor of both — and RSA falls instantly.

```python
import math
g = math.gcd(n_pem, n_log)      # 512-bit -> a real factor
p = g; q = n_pem // g
d = pow(e, -1, (p-1)*(q-1))
m = pow(c, d, n_pem)
print(m.to_bytes((m.bit_length()+7)//8, 'big'))
```

The GCD comes back as a 512-bit number (not 1), so the two keys share a prime. Factoring either modulus with it, recovering `d`, and decrypting `flag.enc`:

```flag
TUCTF{W@tch_Out_f0r_Th3_Backup}
```

(The `archive.b64` is a JWT-looking backup token / flavour; `public.pem` + `portal.log` + `flag.enc` are what matter.)

## Lesson

Keeping an old key around "for audit" bit them: if it shares a prime with the live key, `gcd` of the two moduli factors both. Watch out for the backup.
