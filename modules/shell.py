#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
SHELL MODÜLÜ - Uzaktan komut çalıştır
"""

import subprocess
from core.base import BaseModule

class ShellModule(BaseModule):
    def run(self):
        print("[+] Uzaktan shell başlatılıyor...")
        print("[!] Komut girin (exit ile çık):")
        
        while True:
            cmd = input("[>] $ ")
            
            if cmd.lower() in ['exit', 'quit']:
                break
            
            try:
                result = subprocess.run(
                    cmd,
                    shell=True,
                    capture_output=True,
                    text=True
                )
                
                print(result.stdout if result.stdout else result.stderr)
                
            except Exception as e:
                print(f"[!] Hata: {e}")
    
    def stop(self):
        pass
