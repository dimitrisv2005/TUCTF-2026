# The Wheels on the (CAN)Bus

**Category:** car
**Flag:** `TUCTF{th3_wh33l5_g0_r0und_and_r0und}`

```
nc chal.tuctf.com 30004
```

A text console that puts you on a simulated vehicle CAN bus. You send frames like `send 7DF#0201000000000000` and `listen` to the traffic.

## 1. Baseline traffic

`listen all` showed the usual IDs: `0C8` (RPM, climbing to `0x0320` = 800), and `1A0 / 1B0 / 1B8 / 1C0` all zero (the wheels). None of that mattered in the end.

## 2. Broadcast scan — who answers OBD?

`send 7DF#0201000000000000` (OBD Mode 01, supported PIDs, broadcast). Only `7E8` (engine) and `7E9` replied. Everyone else ignores the OBD broadcast, which is **hint 1**: there are ECUs that don't speak OBD and stay hidden behind it.

## 3. Physical scan — find the hidden ECUs

Instead of the broadcast, hit each request ID `7E0`–`7E7` individually with UDS Tester Present (`3E`) and Extended Session (`10 03`). Now `7E2 → 7EA` (ABS) and `7E3 → 7EB` (TCU) answer too. **Reply ID = request ID + 8.**

[`CarBus_first.py`](CarBus_first.py) is this scan.

## 4. ReadDataByIdentifier

`22 F1xx` against the newly found ECUs. On `7E3`, `22 F1A0` came back as a first frame:

```
10 27 62 F1 A0 54 55 43
```

`0x27` = 39 bytes total, and `54 55 43` is ASCII `TUC`. The flag is a multi-frame ISO-TP response.

## 5. ISO-TP reassembly (hint 2)

A first frame (`1x`) means more is coming. Send a flow-control frame `30 00 00...` **to the request ID** (`7E3`), then collect the consecutive frames (`21`, `22`, ...), strip the PCI byte and the `62 F1 A0` header, and decode ASCII.

[`CarBus_Flag.py`](CarBus_Flag.py) does the full read:

```python
d = read_did(0x7E3, 0x7EB, 'F1A0')
print(d[3:].decode())   # TUCTF{...}
```

```flag
TUCTF{th3_wh33l5_g0_r0und_and_r0und}
```

## Notes for next time

- `7DF` only finds ECUs that speak OBD. For the rest, probe each request ID directly and watch who replies.
- Frame starting with `1x` = first frame, `2x` = consecutive, `3x` = flow control (always sent to the request ID).
- Negative response `7F 22 31` means the DID doesn't exist — that's how you tell which DIDs are worth opening.
