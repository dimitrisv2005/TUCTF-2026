# capture the wrapped

**Category:** forensics (audio stego)
**Flag:** `TUCTF{XJLAPTVNBKLEYLU}`

A "Wavvy" year-in-review page (`capture-the-wrapped.tuctf.com`) — a Spotify-Wrapped parody ([`wavvy.png`](wavvy.png)) that serves five audio tracks. The flag is hidden in a **spectrogram**.

## Grab the tracks

The player pulls `audio/t1.mp3 … t5.mp3` ([`download.png`](download.png)):

```powershell
1..5 | ForEach-Object { curl.exe -sO "https://capture-the-wrapped.tuctf.com/audio/t$_.mp3" }
```

([`t1.mp3`](t1.mp3) … [`t5.mp3`](t5.mp3) are saved here.)

## Read the spectrograms

Open each in Sonic Visualiser (or `ffmpeg -lavfi showspectrumpic`) and look at the high-frequency band. Four of the tracks are just music — nothing drawn in them. **t3** has text painted into the spectrogram around ~20 kHz ([`t3_spectrogram.png`](t3_spectrogram.png)):

```flag
TUCTF{XJLAPTVNBKLEYLU}
```

## Lesson

Classic audio-stego: text drawn into the frequency domain is invisible when you listen but obvious in a spectrogram. With a set of tracks, check every one — only the right one carries the payload.
