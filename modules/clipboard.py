#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
PANO MODÜLÜ - Panoyu oku
"""

import subprocess
from core.base import BaseModule

class ClipboardModule(BaseModule):
    def run(self):
        print("[+] Pano okunuyor...")
        
        try:
            # Linux'ta xclip, Windows'ta powershell
            if os.name == 'posix':
                result = subprocess.run(
                    ['xclip', '-o', '-selection', 'clipboard'],
                    capture_output=True,
                    text=True
                )
            else:
                result = subprocess.run(
                    ['powershell', '-command', 'Get-Clipboard'],
                    capture_output=True,
                    text=True
                )
            
            if result.stdout:
                print(f"[+] Pano içeriği:\n{result.stdout[:200]}")
                self.save_result(
                    {'clipboard': result.stdout},
                    'clipboard.json'
                )
            else:
                print("[!] Pano boş veya erişim yok!")
                
        except Exception as e:
            print(f"[!] Hata: {e}")
    
    def stop(self):
        pass
