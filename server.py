#!/usr/bin/env python3
import http.server
import socketserver
import webbrowser
import os
import sys

# Port numarası
PORT = 9000

# Mevcut dizini web root olarak ayarla
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# HTTP Handler
Handler = http.server.SimpleHTTPRequestHandler

# Sunucuyu başlat
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"🚀 TemizPro Web Sitesi Başlatıldı!")
    print(f"📍 URL: http://localhost:{PORT}")
    print(f"📂 Dizin: {os.getcwd()}")
    print(f"⏹️  Durdurmak için: Ctrl+C")
    print("-" * 50)
    
    # Tarayıcıyı otomatik aç
    try:
        webbrowser.open(f'http://localhost:{PORT}')
        print("🌐 Tarayıcı otomatik açıldı!")
    except:
        print("⚠️  Tarayıcı otomatik açılamadı, manuel olarak açın.")
    
    print("\n✅ Sunucu çalışıyor...")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 Sunucu durduruldu.")
        sys.exit(0)
