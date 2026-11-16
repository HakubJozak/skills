---
name: transcribe
description: Use when transcribing a meeting, call, interview or any recording (video .mkv/.mp4 or audio) into text — "přepiš nahrávku", "transcribe this meeting", "who said what" — Czech, English or mixed, with speaker turns and timestamps.
---

# Transcribe

`~/.claude/skills/transcribe/bin/transcribe [options] <recording>` → `<name>.transcript.md` (speaker turns, `[mm:ss]`) + `<name>.transcript.json` (raw) next to the recording. No args prints the options.

## Confidentiality first

- **Default `--engine local`**: audio never leaves the machine; the transcribing container runs `--network none`.
- **`--engine scribe` (ElevenLabs upload) only when Jakub explicitly allows uploading this recording.** Ask if unsure.
- Enerfis and anything marked confidential: local only, no exceptions.

## Engines

| | local (Docker, 24 cores) | scribe |
|---|---|---|
| Speed per audio minute | turbo ~9 s ASR + ~4 s diarization; large-v3 ~21 s ASR | upload-bound, fast |
| Diarization | sherpa-onnx (pyannote seg-3.0 + WeSpeaker), no HF token | built in |
| Output | casing/punctuation patchy, fillers partly dropped | best: punctuated, fillers, interruptions |

- First local run builds the image from `docker/` and downloads the model into volume `transcribe-models-<hash of requirements.txt>` (turbo 1.6 GB, large-v3 3 GB). The image tag is a hash of `docker/`, so edits there rebuild on the next run; every local run removes superseded `transcribe-whisper` images and `transcribe-models*` volumes.
- Scribe key `ELEVENLABS_API_KEY` comes from `~/Sync/secrets/pexeso/pexeso-env`; the script hands it to curl via fd. Never print it.

## Options worth choosing

- `--lang`: default `auto` (per-segment detection); on Czech it matched forced `cs` word for word. Forcing `cs` on English speech yields invented Czech, so force only single-language recordings.
- `--speakers N` when the head count is known; threshold clustering alone over-splits (stray `S3: and`).
- `--vocab FILE` with names, firms, jargon (`Fakturoid, Pohoda, BPEJ`) → whisper hotwords; fixes proper nouns (`Factoroid`, `blpejky`).
- `--model large-v3` for hard audio; more verbatim and better on rare words, 2.4× slower.

Run long recordings in the background: 45 min ≈ 10 min with turbo.
