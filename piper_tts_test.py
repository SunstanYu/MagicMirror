import time
import os
import numpy as np
import sounddevice as sd
from piper import PiperVoice

def piper_test(model_path="en_US-danny-low.onnx", text="Hello, this is Piper speaking."):
    # 基于脚本目录构建模型路径
    script_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(script_dir, model_path)
    
    print("🧠 Loading Piper model...")
    start = time.time()
    voice = PiperVoice.load(model_path)
    load_time = time.time() - start
    print(f"✅ Model loaded in {load_time:.2f}s")

    print("🗣️ Synthesizing speech...")
    start = time.time()
    audio_stream = voice.synthesize(text)
    synth_time = time.time() - start

    print(f"✅ Synthesis done in {synth_time:.2f}s")
    print("🔊 Playing audio...")
    # 将音频流转换为 numpy 数组
    audio_data = np.concatenate([chunk.audio_int16_array for chunk in audio_stream])
    audio_data = audio_data.astype(np.float32) / 32768.0  # 转换为 float32 并归一化
    sd.play(audio_data, samplerate=voice.config.sample_rate)
    sd.wait()

if __name__ == "__main__":
    piper_test("voice_model\danny\en_US-danny-low.onnx", "Hello! I am Piper. I can work completely offline.")
