# magic star

**Category:** forensics
**Flag:** `TUCTF{m@g1c_byt3s}`

A file `your_did_it.jpg` ([`your_did_it.jpg`](your_did_it.jpg)) that won't open as an image. The title ("magic") points at the file's **magic bytes**.

## The problem

`file your_did_it.jpg` doesn't report a JPEG, and the first bytes are wrong. The file is actually a PNG with a corrupted/zeroed signature — the real content is intact, only the 8-byte PNG header is broken.

## The fix

Overwrite the first 8 bytes with the correct PNG signature `89 50 4E 47 0D 0A 1A 0A` ([`repair.png`](repair.png)):

```powershell
$b = [IO.File]::ReadAllBytes("your_did_it.jpg")
$sig = 0x89,0x50,0x4E,0x47,0x0D,0x0A,0x1A,0x0A
for ($i=0; $i -lt 8; $i++) { $b[$i] = $sig[$i] }
[IO.File]::WriteAllBytes("fixed.png", $b)
```

`fixed.png` ([`fixed.png`](fixed.png)) opens as a yellow star with the flag written across it:

```flag
TUCTF{m@g1c_byt3s}
```

## Lesson

When an image won't open, check the magic bytes first (`xxd | head`). A single wrong header byte makes a perfectly good PNG/JPEG "corrupt" — patch the signature and it renders.
