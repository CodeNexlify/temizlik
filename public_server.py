#!/usr/bin/env python3
import http.server
import socketserver
import webbrowser
import os
import sys
import socket

# Port numarası
PORT = 9000

# Mevcut dizini web root olarak ayarla
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# HTTP Handler
Handler = http.server.SimpleHTTPRequestHandler

# Local IP adresini al
def get_local_ip():
    try:
        # Dummy connection to get local IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        return local_ip
    except:
        return "127.0.0.1"

# Sunucuyu başlat
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    local_ip = get_local_ip()
    
    print("🚀 TemizPro Web Sitesi Başlatıldı!")
    print(f"📍 Local URL: http://localhost:{PORT}")
    print(f"🌐 Network URL: http://{local_ip}:{PORT}")
    print(f"📂 Dizin: {os.getcwd()}")
    print(f"⏹️  Durdurmak için: Ctrl+C")
    print("-" * 60)
    print("📱 Aynı ağdaki diğer cihazlardan erişim için:")
    print(f"   http://{local_ip}:{PORT}")
    print("-" * 60)
    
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
