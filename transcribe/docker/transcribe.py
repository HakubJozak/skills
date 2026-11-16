"""Container entry: faster-whisper ASR + sherpa-onnx diarization → normalized JSON.

  transcribe.py fetch  <model>              download into the cache volume (needs network)
  transcribe.py check  <model>              exit 0 if cached
  transcribe.py run    <audio> <out.json> [options]

Output: {"engine", "model", "language", "duration", "timing", "words": [{text, start, end, speaker}]}
"""

import argparse
import json
import os
import sys
import time

from faster_whisper import WhisperModel, decode_audio
from faster_whisper.utils import download_model

SAMPLE_RATE = 16000
DIAR_DIR = "/opt/diar"


def cmd_fetch(model):
    download_model(model)


def cmd_check(model):
    try:
        download_model(model, local_files_only=True)
    except Exception:
        sys.exit(1)


def transcribe(audio, args):
    model = WhisperModel(
        args.model,
        device="cpu",
        compute_type="int8",
        cpu_threads=args.threads,
        local_files_only=True,
    )

    auto = args.lang == "auto"
    segments, info = model.transcribe(
        audio,
        language=None if auto else args.lang,
        multilingual=auto,
        beam_size=args.beam,
        vad_filter=True,
        word_timestamps=True,
        # Off: stops the "tam si, tam si, tam si" repetition loops on long meetings.
        condition_on_previous_text=False,
        # Hotwords only: adding the same text as initial_prompt triggered "takže první, takže první…" loops.
        hotwords=args.prompt or None,
    )

    words = []
    for segment in segments:
        for w in segment.words or []:
            text = w.word.strip()
            if not text:
                continue

            words.append({"text": text, "start": round(w.start, 2), "end": round(w.end, 2), "speaker": None})

    return words, info.language


def diarize(audio, args):
    import sherpa_onnx

    config = sherpa_onnx.OfflineSpeakerDiarizationConfig(
        segmentation=sherpa_onnx.OfflineSpeakerSegmentationModelConfig(
            pyannote=sherpa_onnx.OfflineSpeakerSegmentationPyannoteModelConfig(model=f"{DIAR_DIR}/segmentation.onnx"),
            num_threads=args.threads,
        ),
        embedding=sherpa_onnx.SpeakerEmbeddingExtractorConfig(model=f"{DIAR_DIR}/embedding.onnx", num_threads=args.threads),
        clustering=sherpa_onnx.FastClusteringConfig(num_clusters=args.speakers or -1, threshold=args.threshold),
        min_duration_on=0.3,
        min_duration_off=0.5,
    )
    if not config.validate():
        sys.exit("diarization config invalid")

    result = sherpa_onnx.OfflineSpeakerDiarization(config).process(audio).sort_by_start_time()
    return [(r.start, r.end, r.speaker) for r in result]


def assign_speakers(words, turns):
    """Each word takes the speaker it overlaps most; no overlap → nearest turn."""
    if not turns:
        return

    for w in words:
        best, best_overlap, best_gap = None, 0.0, float("inf")
        for start, end, speaker in turns:
            overlap = min(end, w["end"]) - max(start, w["start"])
            if overlap > best_overlap:
                best, best_overlap = speaker, overlap
                continue

            gap = max(start - w["end"], w["start"] - end, 0.0)
            if best_overlap == 0.0 and gap < best_gap:
                best, best_gap = speaker, gap

        w["speaker"] = best


def cmd_run(args):
    audio = decode_audio(args.audio, sampling_rate=SAMPLE_RATE)

    t0 = time.monotonic()
    words, language = transcribe(audio, args)
    t1 = time.monotonic()

    turns = [] if args.no_diarize else diarize(audio, args)
    t2 = time.monotonic()
    assign_speakers(words, turns)

    out = {
        "engine": "faster-whisper",
        "model": args.model,
        "language": language,
        "duration": round(len(audio) / SAMPLE_RATE, 2),
        "timing": {"asr_s": round(t1 - t0, 1), "diarize_s": round(t2 - t1, 1), "threads": args.threads, "beam": args.beam},
        "speakers": len({s for _, _, s in turns}),
        "words": words,
    }
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)

    print(json.dumps(out["timing"] | {"duration": out["duration"], "language": language, "speakers": out["speakers"]}))


def main():
    if len(sys.argv) >= 3 and sys.argv[1] in ("fetch", "check"):
        return {"fetch": cmd_fetch, "check": cmd_check}[sys.argv[1]](sys.argv[2])

    p = argparse.ArgumentParser()
    p.add_argument("cmd", choices=["run"])
    p.add_argument("audio")
    p.add_argument("out")
    p.add_argument("--model", default="large-v3-turbo")
    p.add_argument("--lang", default="auto", help="ISO code or 'auto' (per-segment detection, for mixed meetings)")
    p.add_argument("--prompt", default="", help="vocabulary (names, jargon) fed as hotwords")
    p.add_argument("--speakers", type=int, default=0, help="known speaker count; 0 = cluster by threshold")
    p.add_argument("--threshold", type=float, default=0.5, help="clustering threshold; lower → more speakers")
    p.add_argument("--no-diarize", action="store_true")
    p.add_argument("--threads", type=int, default=os.cpu_count())
    p.add_argument("--beam", type=int, default=5)
    cmd_run(p.parse_args())


if __name__ == "__main__":
    main()
