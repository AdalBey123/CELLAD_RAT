from core.base import BaseModule
import subprocess
import json

class LocationModule(BaseModule):
    def run(self):
        print("[+] Konum alınıyor...")
        try:
            result = subprocess.run(['termux-location'], capture_output=True, text=True)
            if result.stdout:
                data = json.loads(result.stdout)
                print(f"[+] Enlem: {data.get('latitude', 'Bilinmiyor')}")
                print(f"[+] Boylam: {data.get('longitude', 'Bilinmiyor')}")
                self.save_result(data, "location.json")
            else:
                print("[!] Konum alınamadı. GPS açık mı?")
        except Exception as e:
            print(f"[!] Hata: {e}")
    def stop(self):
        pass
