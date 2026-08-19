from core.base import BaseModule
import os

class FileModule(BaseModule):
    def run(self):
        print("[+] Dosya modülü...")
        path = input("[>] Dizin (Enter ile /sdcard): ") or '/sdcard'
        try:
            files = os.listdir(path)
            print(f"[+] {path} içindeki dosyalar:")
            for f in files[:10]:
                print(f"    - {f}")
            self.save_result({"path": path, "files": files[:20]}, "file_list.json")
        except Exception as e:
            print(f"[!] Hata: {e}")
    def stop(self):
        pass
