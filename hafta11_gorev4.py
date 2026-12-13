# ============================================================================
# Hafta 11 Laboratuvarı - Görev 4: Sinema Salonu
# Öğrenci Adı Soyadı : Esma Yıldırım
# Öğrenci Numarası   : 20253004004
# Ders               : Python ile Programlama
# Tarih              : 13.12.2026
# Açıklama           : 5 sıra x 8 koltukluk sinema salonu yönetim sistemi.
#                      kod_coz ile koltuk kodunu indekse çevirir; okuyan ve
#                      değiştiren fonksiyonlarla menülü koltuk işlemleri sunar.
# ============================================================================

SIRA_ALFABESI = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def salon_olustur(satir_sayisi=5, sutun_sayisi=8):
    """Belirtilen boyutlarda tüm koltukları '.' (boş) olan salon matrisi oluşturur."""
    return [["." for _ in range(sutun_sayisi)] for _ in range(satir_sayisi)]


def kod_coz(kod, satir_sayisi=5, sutun_sayisi=8):
    """Koltuk kodunu [satır, sütun] indeksine çevirir; geçersizse None döndürür."""
    if not isinstance(kod, str):
        return None

    temiz_kod = kod.strip().upper()
    if len(temiz_kod) < 2:
        return None

    sira_harfleri = SIRA_ALFABESI[:satir_sayisi]
    satir = sira_harfleri.find(temiz_kod[0])
    numara_kismi = temiz_kod[1:]

    if satir == -1 or not numara_kismi.isdigit():
        return None

    koltuk_no = int(numara_kismi)
    if koltuk_no < 1 or koltuk_no > sutun_sayisi:
        return None

    return [satir, koltuk_no - 1]


def koltuk_ayir(salon, kod):
    """Verilen koddaki koltuk boşsa 'X' yaparak ayırır ve durum mesajı döndürür."""
    konum = kod_coz(kod, len(salon), len(salon[0]))
    if konum is None:
        return False, f"{kod} → Geçersiz koltuk"

    satir, sutun = konum
    standart_kod = f"{SIRA_ALFABESI[satir]}{sutun + 1}"
    if salon[satir][sutun] == "X":
        return False, f"{kod} → {standart_kod} dolu"

    salon[satir][sutun] = "X"
    return True, f"{standart_kod} ayrıldı"


def koltuk_iptal(salon, kod):
    """Verilen koddaki koltuk doluysa '.' yaparak rezervasyonu iptal eder."""
    konum = kod_coz(kod, len(salon), len(salon[0]))
    if konum is None:
        return False, f"{kod} → Geçersiz koltuk"

    satir, sutun = konum
    standart_kod = f"{SIRA_ALFABESI[satir]}{sutun + 1}"
    if salon[satir][sutun] == ".":
        return False, f"{standart_kod} zaten boş"

    salon[satir][sutun] = "."
    return True, f"{standart_kod} iptal edildi"


def salon_yazdir(salon):
    """Salon oturma planını sıra harfleri ve sütun numaralarıyla yazdırır."""
    satir_sayisi = len(salon)
    sutun_sayisi = len(salon[0])

    baslik = "  " + " ".join(str(j + 1) for j in range(sutun_sayisi))
    print(baslik)
    for i in range(satir_sayisi):
        koltuklar = " ".join(salon[i][j] for j in range(sutun_sayisi))
        print(f"{SIRA_ALFABESI[i]} {koltuklar}")


def doluluk_bilgisi(salon):
    """Salondaki dolu koltuk sayısını, toplam koltuğu ve doluluk yüzdesini döndürür."""
    satir_sayisi = len(salon)
    sutun_sayisi = len(salon[0])
    toplam = satir_sayisi * sutun_sayisi
    dolu = 0

    for i in range(satir_sayisi):
        for j in range(sutun_sayisi):
            if salon[i][j] == "X":
                dolu += 1

    oran = (dolu / toplam) * 100 if toplam > 0 else 0.0
    return dolu, toplam, oran


def en_bos_sira(salon):
    """En fazla boş ('.') koltuğa sahip ilk sıranın harfini döndürür."""
    en_cok_bos = -1
    en_bos_harf = SIRA_ALFABESI[0]

    for i in range(len(salon)):
        bos_sayisi = 0
        for j in range(len(salon[i])):
            if salon[i][j] == ".":
                bos_sayisi += 1
        if bos_sayisi > en_cok_bos:
            en_cok_bos = bos_sayisi
            en_bos_harf = SIRA_ALFABESI[i]

    return en_bos_harf


def durum_yazdir(salon):
    """Doluluk oranını ve en boş sırayı ekrana yazdırır."""
    dolu, toplam, oran = doluluk_bilgisi(salon)
    bos_harf = en_bos_sira(salon)
    print(f"Doluluk: {dolu}/{toplam} = %{oran:.1f}   En boş sıra: {bos_harf}")


def ornek_demo():
    """Örnek çıktıyı ve farklı boyutlu bir salon testini çalıştırır."""
    print("--- Örnek Sinema Salonu (5x8) ---")
    salon = salon_olustur()
    koltuk_ayir(salon, "A1")
    koltuk_ayir(salon, "E1")

    mesajlar = []
    for istek in ("C4", "C5", "c4", "F1", "A9"):
        _, mesaj = koltuk_ayir(salon, istek)
        mesajlar.append(mesaj)
    print(" · ".join(mesajlar))
    salon_yazdir(salon)
    durum_yazdir(salon)

    print("\n--- Farklı Boyutta Salon Testi (3x4) ---")
    kucuk_salon = salon_olustur(3, 4)
    print("kod_coz('c4', 3, 4) →", kod_coz("c4", 3, 4))
    print("kod_coz('D1', 3, 4) →", kod_coz("D1", 3, 4))
    _, m1 = koltuk_ayir(kucuk_salon, "A2")
    _, m2 = koltuk_ayir(kucuk_salon, "A3")
    _, m3 = koltuk_iptal(kucuk_salon, "A2")
    print(f"{m1} · {m2} · {m3}")
    salon_yazdir(kucuk_salon)
    durum_yazdir(kucuk_salon)


def menu_calistir():
    """Kullanıcı etkileşimli sinema salonu menü döngüsünü çalıştırır."""
    salon = salon_olustur()
    while True:
        print("\n=== Sinema Salonu Menüsü ===")
        print("1 - Salon planını yazdır")
        print("2 - Koltuk ayır")
        print("3 - Koltuk iptal et")
        print("4 - Doluluk oranı ve en boş sıra")
        print("0 - Çıkış")

        try:
            secim = input("Seçiminiz: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nProgram sonlandırıldı.")
            break

        if secim == "1":
            salon_yazdir(salon)
        elif secim == "2":
            try:
                kod = input("Ayırmak istediğiniz koltuk kodu (örn. C4): ")
            except (EOFError, KeyboardInterrupt):
                break
            _, mesaj = koltuk_ayir(salon, kod)
            print(mesaj)
        elif secim == "3":
            try:
                kod = input("İptal edilecek koltuk kodu (örn. C4): ")
            except (EOFError, KeyboardInterrupt):
                break
            _, mesaj = koltuk_iptal(salon, kod)
            print(mesaj)
        elif secim == "4":
            durum_yazdir(salon)
        elif secim == "0":
            print("Çıkış yapıldı.")
            break
        else:
            print("Geçersiz seçim, lütfen tekrar deneyin.")


if __name__ == "__main__":
    ornek_demo()
    menu_calistir()
