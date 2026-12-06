# Roast of the Month

**Category:** web
**Flag:** `TUCTF{1d0r_want_C0ff33_anym0r3}`

"Roast of the Month Club" (`roast-of-the-month.tuctf.com`) — a monthly specialty-coffee site with **Recipes** and **Community Uploads** ([`landing.png`](landing.png)). The flag (`1d0r_want_C0ff33_anym0r3`) spells out the bug: **IDOR**.

## Recon

The homepage advertises "community-submitted coffee recipes, staff favorites, and the latest roast evaluations selected for review." The interesting surface is the content that's supposed to be private/under review — the roast **evaluations** and community uploads are fetched by a sequential object ID.

## The bug: Insecure Direct Object Reference

Each roast evaluation / uploaded item is served by a direct ID in the URL (something like `?id=` / `/review/<n>` / `/uploads/<n>`), and the server returns it **without checking that the object belongs to you or is actually "selected for review."** The public page only links the handful of approved items, but nothing stops you from walking the IDs.

Enumerating the IDs (decrement/increment from a known one, or just fuzz the range) turns up an evaluation that isn't meant to be public — the one holding the flag:

```
GET /review/<n>      # or ?id=<n> / /uploads/<n>
```

Walk the numbers until the hidden "staff" entry shows up.

```flag
TUCTF{1d0r_want_C0ff33_anym0r3}
```

## Lesson

Serving objects by a guessable, sequential ID without an ownership/authorization check is textbook IDOR. "Only linked to approved items" is not access control — enumerate the IDs and the private records fall out.
