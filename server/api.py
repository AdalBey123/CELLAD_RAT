#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
FLASK API - Web kontrol paneli
"""

from flask import Flask, render_template, jsonify, request
import json
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/api/status')
def status():
    return jsonify({
        'status': 'online',
        'version': '3.0',
        'modules': ['camera', 'sms', 'location', 'files', 'microphone', 'contacts', 'clipboard', 'shell']
    })

@app.route('/api/command', methods=['POST'])
def command():
    cmd = request.json.get('cmd', '')
    # Komut çalıştırma (güvenlik açısından sadece demo)
    return jsonify({'result': f'Komut çalıştırıldı: {cmd}'})

def start_api(config):
    host = config.get('SERVER', {}).get('host', '127.0.0.1')
    port = config.get('SERVER', {}).get('port', 5000)
    
    print(f"[+] Web panel başlatılıyor: http://{host}:{port}")
    app.run(host=host, port=port, debug=False)
