# Stale Press

**Category:** web
**Flag:** `TUCTF{n0b0dy_upd4t3d_th3_r0b0t1cs_bl0g}`

A neglected WordPress site — "Rusty Rivets Robotics Club" — whose webmaster graduated and never updated it. The stale version is the point.

## Recon

Standard WordPress. The installed plugins include a custom one, **RG Helper 6** (`rg5-helper`, v6.0), alongside the usual Akismet / Hello Dolly / a half-finished robot gallery. That custom plugin version string is the lead.

## The chain

The custom plugin is vulnerable to a pre-auth RCE PoC published as **CVE-2026-63030** (batch route confusion) chained with **CVE-2026-60137** (UNION SQLi). Reference tool: [`gitTool.txt`](gitTool.txt) → `https://github.com/shinthink/CVE-2026-63030`.

Running the PoC against the instance ([`exploit.png`](exploit.png)):

- **Step 1** — verify the batch endpoint + route-confusion desync (markers `parse_path_failed`, `rest_batch_not_allowed`, `block_cannot_read`).
- **Step 2** — UNION SQLi recon: MariaDB 11.8.9, db `wordpress`, prefix `wp_`, admin login `rivets_admin` (hash dumped).
- **Step 3** — create a fresh administrator via oEmbed post-cache poisoning (seed the oEmbed cache with loopback URLs, then submit a changeset that creates a user).

That mints an admin (`wp2_bb605a28` / a generated password); log in at `/wp-login.php` ([`wp_admin.png`](wp_admin.png)).

## Getting the flag

From admin → RCE on the box. Grepping the filesystem for `TUCTF{`:

- `/opt/ctf/flag.sha256` is only the hash.
- `/home/flag` is `700` (no direct read), but there's a setuid `/readflag` (`-rws--x--x`, owned by `flag`). Running it ([`readflag.png`](readflag.png)):

```flag
TUCTF{n0b0dy_upd4t3d_th3_r0b0t1cs_bl0g}
```

The `seed-site.sh` build script confirms the story: random admin password discarded at build time, content pre-seeded, and the flag readable only via the setuid helper.
