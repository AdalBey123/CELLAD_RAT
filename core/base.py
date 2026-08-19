from abc import ABC, abstractmethod
import json
import os

class BaseModule(ABC):
    @abstractmethod
    def run(self):
        pass
    
    @abstractmethod
    def stop(self):
        pass
    
    def save_result(self, data, filename):
        os.makedirs('logs', exist_ok=True)
        with open(f'logs/{filename}', 'w') as f:
            json.dump(data, f, indent=4)
        print(f"[+] Sonuç kaydedildi: logs/{filename}")
