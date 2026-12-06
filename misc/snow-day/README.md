# Snow Day

**Category:** misc (interactive / netcat game)
**Flag:** `TUCTF{pl0w3d_1n_by_d4wn_d3210776}`

```
socat -,raw,echo=0 tcp:chal.tuctf.com:30009
# or: stty raw -echo; nc chal.tuctf.com 30009; stty sane
```

You drive a snow plow (a curses TUI) and must clear the road to County General hospital before dawn. The banner warns: *"You can't make it on the fuel you start with."* It needs an 80×24 terminal. The clock only starts once you first steer, so you can do all the radio work while parked.

## Recon: the radio

Controls: WASD/arrows steer, Space stops, `/` opens the dispatch radio, `M` map, `Q` quit. Hint 1 says dispatch knows more commands than you'd think, so `help` on the radio lists:

```
who, status, weather, transfer <unit> <gallons> <yard code>
```

`transfer` is the interesting one, but with no args it hints the "yard code" is "on the board at th…" (truncated at 80 cols) — a code shown at the yard.

## Mapping the transfer rules (dead ends)

- Own unit number without a valid code → "No unit by that number tonight."
- Negative gallons → "Gallons is a whole number, hon." (positive ints only)
- Using the top-bar "Shift" hex as the code → "That's not what's on the yard board."
- More than you own → "You've only got 79 gallons." (balance is checked)
- `2^31 / 2^32` / huge values to overflow the balance check → still capped (big-int, no overflow)

So: positive integers, can't exceed balance, no overflow, and you need the real yard code.

## Reading the yard code

The map is colour half-block pixel-art; the "board at the yard" is a sign in the top-left drawn in big pixel-letters, different every session. Just read it off your colour terminal (in my winning run: `FRUK`). To read it reliably I rendered the 80×24 colour buffer to a PNG with `pyte`.

## The bug: transfer to yourself

Hint 2: *"Which units can you transfer to?"* With a **valid** yard code, transferring to your **own** unit number is accepted — and it credits the gallons without deducting them (dest == source, added but not subtracted):

```
transfer 26 1 FRUK     ->  fuel 79 -> 80   (+1, net gain!)
```

The balance check still caps a single transfer at your current fuel, so each self-transfer at most doubles you:

```
transfer 26 79  FRUK -> ~158
transfer 26 158 FRUK -> ~316
```

The tank caps at 200, but that's fine — you can refuel to full for free, anywhere, any time. Effectively infinite fuel.

## Finishing

Top up to 200, drive south-east to County General (the red tile) plowing the road, and `transfer <you> <fuel> CODE` whenever you run low. The only real limit left is the dawn clock, so head straight. Clearing the road to the hospital prints the flag.

```flag
TUCTF{pl0w3d_1n_by_d4wn_d3210776}
```

Full notes in [`snow_day_writeup.txt`](snow_day_writeup.txt).
