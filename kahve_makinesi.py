#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dünyanın En Yavaş Kahve Makinesi
Bu kod gerçekten çalışır ve kahve yapar... ama çok yavaş.
"""

import time
import random
import sys

def dramatik_bekle(saniye, mesaj):
    print(mesaj)
    for i in range(saniye):
        print(f"Bekleniyor... {i+1}/{saniye} saniye geçti. Kahve hâlâ hazır değil.")
        time.sleep(1)
        if random.random() < 0.1:
            print("Makine içinden bir şeyler kırıldı gibi ses geldi. Normal.")

def kahve_yap():
    print("=" * 50)
    print("DÜNYANIN EN YAVAŞ KAHVE MAKİNESİ BAŞLATILIYOR")
    print("=" * 50)
    print("Lütfen sabırlı olun. Bu makine zamanın kendisiyle inatlaşıyor.")
    print()
    
    dramatik_bekle(3, "Su ısıtılıyor... (yavaş yavaş, çünkü acele işe şeytan karışır)")
    print("Su ısındı mı? Emin değilim. Bir daha kontrol edeyim.")
    dramatik_bekle(2, "Su tekrar ısıtılıyor, emin olmak için.")
    
    print("\nKahve çekirdekleri öğütülüyor...")
    for _ in range(5):
        print("Çıt... çıt... çıt... (makine düşünüyor)")
        time.sleep(0.8)
    
    print("\nKahve demleniyor. Bu kısım özellikle yavaş.")
    dramatik_bekle(7, "Demleme işlemi devam ediyor. Evrenin genişlemesi kadar yavaş.")
    
    print("\nSüt ekleniyor... yoksa eklenmiyor mu?")
    time.sleep(2)
    print("Süt eklenmedi. Çünkü makine kararsız.")
    
    print("\n" + "=" * 50)
    print("KAHVENİZ HAZIR! (muhtemelen soğuk)")
    print("İçmeden önce bir 5 dakika daha bekleyin, belki ısınır.")
    print("=" * 50)
    print("\nAfiyet olsun. Ya da olsun olmasın, zaten geç oldu.")

if __name__ == "__main__":
    try:
        kahve_yap()
    except KeyboardInterrupt:
        print("\n\nMakine kapatıldı. Kahve hiçbir zaman hazır olmayacak. Böyle olsun.")
        sys.exit(0)

# Gizli not: bazen en yavaş olan, en derin düşünen olur. Sabır, her şeyin ilacıdır... veya değildir.
