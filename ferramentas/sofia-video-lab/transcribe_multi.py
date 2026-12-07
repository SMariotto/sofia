import sys, wave, json
import numpy as np
import sherpa_onnx

wav_path, out_json, prec, max_speech, min_sil, mtps = sys.argv[1:7]
model = sys.argv[7] if len(sys.argv) > 7 else "small"
M = f"/home/claude/asr/sherpa-onnx-whisper-{model}/"
suffix = ".int8" if prec == "int8" else ""

with wave.open(wav_path, "rb") as w:
    audio = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0

rec = sherpa_onnx.OfflineRecognizer.from_whisper(
    encoder=f"{M}{model}-encoder{suffix}.onnx",
    decoder=f"{M}{model}-decoder{suffix}.onnx",
    tokens=f"{M}{model}-tokens.txt",
    language="pt", task="transcribe", num_threads=2,
)

cfg = sherpa_onnx.VadModelConfig()
cfg.silero_vad.model = "/home/claude/asr/silero_vad.onnx"
cfg.silero_vad.min_silence_duration = float(min_sil)
cfg.silero_vad.min_speech_duration = 0.2
cfg.silero_vad.max_speech_duration = float(max_speech)
cfg.sample_rate = 16000
vad = sherpa_onnx.VoiceActivityDetector(cfg, buffer_size_in_seconds=60)
win = cfg.silero_vad.window_size
segs = []

def drain():
    while not vad.empty():
        s = vad.front
        start = s.start / 16000.0
        dur = len(s.samples) / 16000.0
        st = rec.create_stream()
        if float(mtps) > 0:
            st.set_option("max_tokens_per_second", mtps)
        st.accept_waveform(16000, s.samples)
        rec.decode_stream(st)
        segs.append({"start": round(start, 2), "end": round(start + dur, 2), "text": st.result.text.strip()})
        vad.pop()

for i in range(0, len(audio), win):
    vad.accept_waveform(audio[i:i + win])
    drain()
vad.flush()
drain()
json.dump(segs, open(out_json, "w"), ensure_ascii=False, indent=1)
print(out_json, len(segs))
