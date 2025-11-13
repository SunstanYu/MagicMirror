import io
import time
import os
from google.cloud import speech

def google_test(audio_path="resource/short_speech.flac", cred_path="valid-meridian-477720-a7-35a952ac4296.json"):
    # 基于脚本目录构建凭证文件路径
    script_dir = os.path.dirname(os.path.abspath(__file__))
    cred_path = os.path.join(script_dir, cred_path)
    audio_path = os.path.join(script_dir, audio_path)
    # ✅ 显式加载服务账号密钥文件
    client = speech.SpeechClient.from_service_account_file(cred_path)

    with io.open(audio_path, "rb") as f:
        content = f.read()

    audio = speech.RecognitionAudio(content=content)
    config = speech.RecognitionConfig(
        encoding=speech.RecognitionConfig.AudioEncoding.FLAC, # LINEAR16 for wav
        language_code="en-US",
    )

    start = time.time()
    response = client.recognize(config=config, audio=audio)
    end = time.time()

    text = ""
    for result in response.results:
        text += result.alternatives[0].transcript

    print(f"🧠 [Google Result]: {text}")
    print(f"⚡ Processing Time: {end - start:.2f} sec")

if __name__ == "__main__":
    google_test()
