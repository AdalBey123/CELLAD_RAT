#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
MİKROFON MODÜLÜ - Ses kaydet
"""

import time
from core.base import BaseModule

try:
    import pyaudio
    import wave
except:
    print("[!] PyAudio kurulu değil. Çalıştır: pip install pyaudio")

class MicrophoneModule(BaseModule):
    def run(self):
        print("[+] Mikrofon kaydı başlatılıyor (5 saniye)...")
        
        try:
            CHUNK = 1024
            FORMAT = pyaudio.paInt16
            CHANNELS = 1
            RATE = 44100
            RECORD_SECONDS = 5
            
            p = pyaudio.PyAudio()
            stream = p.open(
                format=FORMAT,
                channels=CHANNELS,
                rate=RATE,
                input=True,
                frames_per_buffer=CHUNK
            )
            
            frames = []
            for _ in range(0, int(RATE / CHUNK * RECORD_SECONDS)):
                data = stream.read(CHUNK)
                frames.append(data)
            
            stream.stop_stream()
            stream.close()
            p.terminate()
            
            filename = f"logs/microphone_{int(time.time())}.wav"
            wf = wave.open(filename, 'wb')
            wf.setnchannels(CHANNELS)
            wf.setsampwidth(p.get_sample_size(FORMAT))
            wf.setframerate(RATE)
            wf.writeframes(b''.join(frames))
            wf.close()
            
            print(f"[+] Ses kaydedildi: {filename}")
            
        except Exception as e:
            print(f"[!] Hata: {e}")
    
    def stop(self):
        pass
