# SuperSync

**Category:** web
**Flag:** `TUCTF{D0yousupp0rtr0b0t$}`

A conference-management site (`supersync.tuctf.com`) with a public homepage and a "Supervisor Login". The organizer dashboard at `/organizer/dashboard` holds a pinned internal note containing the flag — the only thing between you and it is a session cookie.

## The bug

The app gates `/organizer/dashboard` on a cookie value rather than any real server-side auth check, and the expected cookie is guessable / recoverable from the client side. Setting it and reloading drops you straight onto the organizer dashboard:

```js
document.cookie = "summit_session=CONF-4bd8f7-29f1c8; path=/";
location.href = "/organizer/dashboard";
```

([`cookie.png`](cookie.png))

## The flag

The dashboard ([`dashboard.png`](dashboard.png)) shows attendee metrics, pending speaker approvals, and an **Organizer Notes** panel with a pinned internal note:

```flag
TUCTF{D0yousupp0rtr0b0t$}
```

## Lesson

"Supervisor" pages that trust a client-settable session cookie with no server-side verification are broken by design — forge the cookie, read the admin view.
