# ordering

**Category:** forensics
**Flag:** `TUCTF{wow_d0n1_yo3_l0V3_w1R3s@rk}`

A packet capture, [`dns_stuff.pcap`](dns_stuff.pcap), with a handful of DNS queries to `*.ordering.com`. The subdomain label of each query is a hex chunk; concatenate the chunks and decode to ASCII. The title warns that **ordering** matters.

## Extract the chunks

```python
from scapy.all import rdpcap, DNS, DNSQR
pkts = rdpcap("dns_stuff.pcap")
rec = []
for p in pkts:
    if p.haslayer(DNSQR):
        q = p[DNSQR].qname.decode().rstrip('.')
        rec.append((float(p.time), q.split('.')[0]))
```

Five chunks. The question is which order to join them in.

## The trick: file order vs timestamp order

The packets as stored in the file are **not** in the order they were sent. Decoding in file order gives garbage:

```
file order      -> TUCTF{wow_d0n1_yw1R3s@rk}o3_l0V3_
timestamp order -> TUCTF{wow_d0n1_yo3_l0V3_w1R3s@rk}
```

Sorting by packet timestamp before concatenating is what produces a clean flag ([`decode.png`](decode.png)):

```python
def decode(items):
    h = "".join(c for _, c in items)
    return bytes.fromhex(h).decode()
decode(sorted(rec, key=lambda x: x[0]))
```

```flag
TUCTF{wow_d0n1_yo3_l0V3_w1R3s@rk}
```

## Lesson

Capture/file order isn't send order. When a challenge is called "ordering," sort by timestamp (or by DNS txid) before reassembling exfiltrated data.
