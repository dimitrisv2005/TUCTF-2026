# You Wouldn't Download a Car

**Category:** car
**Flag:** `TUCTF{d0nt_p1r4t3_v3h1cl35}`

```
nc chal.tuctf.com 30006
```

A test bench wired to a car's CAN bus over the socket. The banner says *"Time on the bench only passes when you send a frame or wait."* The title ("download a car") is a nudge toward the UDS **upload/download** services.

## The idea

UDS has `RequestUpload` (`0x35`) — the *tester* reads memory *out of* the ECU (confusingly, "upload" is ECU → tester). If it's left open, you can dump memory and the flag lives in it. The challenge even hints at *"nothing at all"* living at a round address, so I aimed at `0x00010000`.

## The chain

1. Wake it and open sessions: `3E 00` (TesterPresent), `10 03` (extended), `10 02` (programming) — upload usually needs a non-default session.
2. `RequestUpload` at `0x00010000`, `addressAndLengthFormatIdentifier = 0x44` (4-byte size | 4-byte address), size `0x2000`.
3. If it answers `0x75` (positive), pull the data with `TransferData` (`0x36`, block counter incrementing) until it stops, then `RequestTransferExit` (`0x37`).
4. Scan the blob for `TUCTF{...}`.

Two scripts:
- [`solve.py`](solve.py) — raw socket, sends UDS PDUs directly, with ReadMemoryByAddress (`0x23`) as a fallback.
- [`bench.py`](bench.py) — the bench-console variant that frames everything as ISO-TP over `send 7E3#...` and reassembles the reply.

## Result

The upload was accepted and the dump started with a telematics firmware banner, then the flag sitting in a build tag:

```
@0000: VCFWTELEMATX2.6.1
@0C1A: TELEMATX application 2.6.1 (release)
@0C3F: (c) 2026 TU Motors Connected Services
@0D30: TUCTF{d0nt_p1r4t3_v3h1cl35}
```

```flag
TUCTF{d0nt_p1r4t3_v3h1cl35}
```

## Notes

- Reply ID = request ID + 8 (`7E3 → 7EB`).
- A negative response `7F 35 xx` tells you which NRC you hit (e.g. `0x33` securityAccessDenied, `0x70` uploadDownloadNotAccepted) — useful for deciding whether you need a different session before the upload is accepted.
