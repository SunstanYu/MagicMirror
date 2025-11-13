import wave, json, time
from vosk import Model, KaldiRecognizer

wf = wave.open("E:/Code/MagicMirror/resource/OSR_us_000_0010_16k.wav", "rb")
model = Model("E:\Code\MagicMirror\model")
rec = KaldiRecognizer(model, wf.getframerate())

start = time.time()
while True:
    data = wf.readframes(8000)
    if len(data) == 0:
        break
    if rec.AcceptWaveform(data):
        print(json.loads(rec.Result()))
    else:
        print(json.loads(rec.PartialResult()))
print(json.loads(rec.FinalResult()))
print(f"耗时: {time.time() - start:.2f} 秒")

