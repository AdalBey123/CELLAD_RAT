from core.base import BaseModule
import subprocess
import time

class CameraModule(BaseModule):
    def run(self):
        print("[+] Kamera açılıyor...")
        try:
            filename = f"/sdcard/DCIM/cellad_{int(time.time())}.jpg"
            subprocess.run(['termux-camera-photo', filename], check=True)
            print(f"[+] Fotoğraf çekildi: {filename}")
        except:
            print("[!] Termux API kurulu değil! pkg install termux-api")
    def stop(self):
        pass
