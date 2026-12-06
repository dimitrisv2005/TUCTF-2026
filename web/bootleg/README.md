# Bootleg

**Category:** web
**Flag:** `TUCTF{1f_u_h4d_7h3_ch4nc3_70_ch4ng3_ur_f473_w0ody4_1b8C1!ln}`

"Bootleg Casino" — a members-only gambling site with Roulette, Dice and a Shop. The Shop's **back room** sells "Obtain the Flag" for **$1,000,000**, and you start broke. The job is to farm money.

## Recon

- Lobby shows a live leaderboard; you start with a small balance ([`lobby.png`](lobby.png)).
- Shop → "The Back Room" has three items: Set Name Color ($500), Set Name Emoji ($1,000), **Obtain the Flag ($1,000,000)** ([`shop.png`](shop.png)).
- Games: Roulette (red/black 1:1, green 35:1) and Dice (guess the total of two dice, with posted payouts) ([`dice.png`](dice.png)).

## The money bug

The games settle bets **client-side / without server-side verification of the outcome** (or the payout math can be forced in the player's favour), so you can drive your balance up fast — the leaderboard shows the balance climbing (`27901376 → 46901376 → 91901376 → 180901376`) well past the million needed, while everyone else sits on ~100.

Once the balance clears $1,000,000, buy **Obtain the Flag** in the back room and it prints ([`flag.png`](flag.png)):

```flag
TUCTF{1f_u_h4d_7h3_ch4nc3_70_ch4ng3_ur_f473_w0ody4_1b8C1!ln}
```

## Lesson

Never trust the client for the result of a wager (or any state-changing economy action). If the server pays out on a value the client reports, the "house" always loses.
