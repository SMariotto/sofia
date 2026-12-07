import sys, wave, json
import numpy as np
import sherpa_onnx

wav_path, out_json = sys.argv[1], sys.argv[2]
M = "/home/claude/asr/sherpa-onnx-whisper-small/"

with wave.open(wav_path, "rb") as w:
    assert w.getframerate() == 16000 and w.getnchannels() == 1 and w.getsampwidth() == 2
    audio = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0

rec = sherpa_onnx.OfflineRecognizer.from_whisper(
    encoder=M + "small-encoder.int8.onnx",
    decoder=M + "small-decoder.int8.onnx",
    tokens=M + "small-tokens.txt",
    language="pt",
    task="transcribe",
    num_threads=2,
)

cfg = sherpa_onnx.VadModelConfig()
cfg.silero_vad.model = "/home/claude/asr/silero_vad.onnx"
cfg.silero_vad.min_silence_duration = 0.3
cfg.silero_vad.min_speech_duration = 0.25
cfg.silero_vad.max_speech_duration = 20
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
        st.accept_waveform(16000, s.samples)
        rec.decode_stream(st)
        segs.append({"start": round(start, 2), "end": round(start + dur, 2), "text": st.result.text.strip()})
        print(f"{start:7.2f} {start+dur:7.2f} {segs[-1]['text']}", flush=True)
        vad.pop()

for i in range(0, len(audio), win):
    vad.accept_waveform(audio[i:i + win])
    drain()
vad.flush()
drain()

json.dump(segs, open(out_json, "w"), ensure_ascii=False, indent=1)
print("segmentos:", len(segs))
