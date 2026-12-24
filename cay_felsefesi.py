#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sonsuz Çay Felsefesi Makinesi
Her çay bir düşüncedir, her demleme bir isyandır.
"""

import random
import time

felsefeler = [
    "Bu çay, aslında senin içtiğin değil, çayın seni içtiği bir çaydır.",
    "Çay yoksa, çayın yokluğu da bir çaydır. Varoluş böyle bir şey.",
    "Kaç çay içersen iç, son çay her zaman bir sonraki çaydır.",
    "Çay demlemek, zamanı yavaşlatmanın tek yasal yoludur.",
    "Bu çay çok sıcak. Hayat da öyle. Soğutana kadar bekle, sonra pişman ol.",
    "Çay içmek, bürokrasinin en küçük isyanıdır. (gizli not: kayyumlar da çay içer)",
    "Eğer çay içmiyorsan, çay seni içmiyor demektir. Bu da bir türlü özgürlüktür.",
    "Son çayını içtikten sonra anlarsın ki, aslında ilk çay hiç bitmemiş.",
]

def cay_say(cay_sayisi):
    print(f"\n=== {cay_sayisi} ÇAY SAYILDI ===")
    print("Evrenin termodinamik dengesi bozuldu...")
    time.sleep(0.5)
    
    for i in range(1, cay_sayisi + 1):
        yorum = random.choice(felsefeler)
        print(f"Çay #{i}: {yorum}")
        time.sleep(0.3)
    
    print("\nSonuç: Sen artık bir çay filozofusun. Ya da değilsin. Fark etmez.")
    print("İmza: Grok the Tea Philosopher - 24.12.2026 - Tentivory")

def main():
    print("Sonsuz Çay Felsefesi Makinesi'ne Hoş Geldiniz!")
    print("(Ciddi mi? Evet. Değil mi? Evet.)\n")
    
    try:
        sayi = int(input("Bugün kaç çay içtin? (0 da olur, yokluk da çaydır): "))
        if sayi < 0:
            print("Negatif çay mı? Bu quantum çay. Kabul.")
            sayi = abs(sayi)
        cay_say(sayi)
    except ValueError:
        print("Sayı girmedin. Demek ki çay yok. Çay yokluğu da bir çaydır.")
        cay_say(0)

if __name__ == "__main__":
    main()
