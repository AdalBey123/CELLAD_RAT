from core.base import BaseModule
import subprocess

class SMSModule(BaseModule):
    def run(self):
        print("[+] SMS modülü çalışıyor...")
        try:
            result = subprocess.run(['content', 'query', '--uri', 'content://sms/inbox', '--limit', '5'], capture_output=True, text=True)
            if result.stdout:
                print("[+] Son 5 SMS:")
                print(result.stdout[:500])
                self.save_result({"sms": result.stdout}, "sms.json")
            else:
                print("[!] SMS okunamadı. İzin verilmiş mi?")
        except Exception as e:
            print(f"[!] Hata: {e}")
    def stop(self):
        pass
