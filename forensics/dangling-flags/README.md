# dangling flags

**Category:** forensics
**Flag:** `TUCTF{y0u_f0und_th3_d4ngl1ng_c0mm1t}`

A git repo packed in [`snackbot.tar.gz`](snackbot.tar.gz). The name is a dead giveaway: a **dangling** (unreachable) git object is a commit/blob no branch or tag points to — left behind by a `reset`, amend, or deleted branch. Git doesn't erase them immediately; they sit in `.git/objects`. So I expected the secret in an orphaned commit, not in the visible files.

## 1. Normal history looks clean

```bash
git log --oneline --all --graph
```

Ten innocent commits ending in "final polish." `--all` follows every branch and tag, and the flag still doesn't appear — exactly the signature of something unreachable.

## 2. fsck to list unreachable objects

```bash
git fsck --full
```

```
dangling commit 80fe9e7cfa8326aca34f0513f50f2c23c499531f
dangling commit 84f16a010077efb2ff2470e211dc7c193105b410
dangling commit 36d61bc13f0fb084ddeb00eb313080be1e018304
```

Three commits that exist but nothing points to. (The noisy `bad sha1 file: ... ._xxxx` lines are just macOS `._` metadata junk from the archive — not real git objects, ignore them.)

## 3. Read each commit

```bash
git show 80fe9e7...
```

The flag isn't in a file — it's in the **commit message**:

```
oops left the real flag in here: TUCTF{y0u_f0und_th3_d4ngl1ng_c0mm1t}
```

The other two are deliberate decoys: a wrong-format `flag{r0t4t3d_2019...}` labelled "old flag," and fake AWS creds labelled "not the flag."

```flag
TUCTF{y0u_f0und_th3_d4ngl1ng_c0mm1t}
```

## Lesson

`name hints "dangling"` → `git log --all` proves it's off every ref → `git fsck --full` surfaces the orphaned commits → `git show` reveals the message. `git reflog` or `git rev-list --all --objects` would also get you there, but `fsck --full` is cleanest for unreachable commits.
