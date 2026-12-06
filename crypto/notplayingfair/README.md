# notplayingfair

**Category:** crypto
**Flag:** `TUCTF{youreallydecryptedmycipher}`

## The challenge

A single text file ([`notplayingfair.txt`](notplayingfair.txt)):

> totally hecked everything, when ordeals reward determination, invest succulently, happy all rewarded vetted entaglement sensually taken. Sorry was just trying to get on my shakespear if you feel me. Been thinking a lot about columns and boxes recently. Just me I guess. Here is a string `xpxhhrjzkzlebvvydasqvkkoahcr` good luck!

## 1. Identify the cipher

- The title **notplayingfair** is a pun on **Playfair**.
- "columns and boxes" points at the 5×5 grid — Playfair works on letter pairs inside a square.
- `xpxhhrjzkzlebvvydasqvkkoahcr` is 28 letters, an even number, which fits a pair cipher.

## 2. Find the key

The first sentence is forced, nonsense wording — in a CTF that usually means an acrostic. First letter of each word:

```
t h e w o r d i s h a r v e s t  →  THE WORD IS HARVEST
```

So the key is **HARVEST**. The Shakespeare line is flavour/misdirection.

## 3. Build the grid

Key letters without repeats, then the rest of the alphabet (I/J share a cell):

```
H A R V E
S T B C D
F G I K L
M N O P Q
U W X Y Z
```

## 4. Decrypt pair by pair

Split into pairs (`XP XH HR JZ ...`) and reverse the three Playfair rules — same row → letter to the left, same column → letter above, rectangle → swap columns. `XP`: X is (row4,col2), P is (row3,col3) → rectangle → `YO`. All pairs give:

```
YOUREALXLYDZCRYPTEDMYCIPHEBV
```

## 5. Clean up

- The `X` in `REALXLY` is Playfair filler inserted to split the doubled `LL` → remove it → REALLY.
- `DZ` and `BV` are quirks from the author's encryption (they're why my first flag guesses failed), but the sentence is clear.

```flag
TUCTF{youreallydecryptedmycipher}
```

## Lesson

For classical-cipher challenges, read the title and the surrounding text for the cipher name and the hidden key (usually an acrostic), run the decryption in code, and expect small imperfections — try variants like stripping filler letters or changing case.
