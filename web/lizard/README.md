# Lizard

**Category:** web
**Flag:** `TUCTF{l1z&rd_phas3_m0dulat1on}`

A rhythm game at `lizard.tuctf.com`. The page loads `/static/game.js`, which opens a WebSocket to `/ws`. **All scoring is server-side**, so you beat it by talking to the socket directly instead of playing.

## The protocol

Three client messages:

```js
{type:"startGame"}
{type:"stopGame"}
{type:"keyPress", lane: <0-3>, time: Date.now()}
```

The server streams `gameUpdate` with the full state: `{ score, multiplier, combo, isPlaying, bpm, lizards: [ {id, lane, position, speed, active}, ... ] }`. Each lizard falls down its lane with `position` going `0 → 1`; a `keyPress` scores only if a lizard in that lane is at `position ≈ 0.90–0.96` (the hit zone). Lane map: `0=←, 1=↑, 2=↓, 3=→`.

## The scoring rules

- Hit → `score += base × multiplier`, `combo++`.
- Multiplier climbs with combo: x1, then x5 at combo 20, x10 at 30, +5 every 10 after.
- **Anything that breaks the chain resets combo (and multiplier) to 0** — a miss, *and also any lizard you let fall past without hitting it.*

So a perfect auto-player never misses and never lets a lizard fall: fire exactly once per lizard, inside the clean part of the hit window.

## The bot

[`bot.py`](bot.py) (paste into the console) reads `gameUpdate`, and for every active lizard at `0.90 ≤ position ≤ 0.96` that hasn't been fired yet, sends one `keyPress` on its lane:

```js
for (const z of s.lizards) {
  if (z.active && z.position >= 0.90 && z.position <= 0.96 && !fired.has(z.id)) {
    fired.add(z.id);
    ws.send(JSON.stringify({type:'keyPress', lane: z.lane, time: Date.now()}));
  }
}
```

On `win`, the server sends the flag JSON-escaped (`&` is `&`, which is why the flag has a literal `&` in it), and the bot logs it.

```flag
TUCTF{l1z&rd_phas3_m0dulat1on}
```

## Lesson

When all scoring is server-side, don't play — script the protocol. A perfect combo (never miss, never let one fall) drives the multiplier to the win threshold, and the server hands over the flag.
