# ============================================================================
# Hafta 11 Laboratuvarı - Görev 1: Matris Araçları
# Öğrenci Adı Soyadı : Esma Yıldırım
# Öğrenci Numarası   : 20253004004
# Ders               : Python ile Programlama
# Tarih              : 13.12.2026
# Açıklama           : İki boyutlu listelerle matris yazdırma, satır/sütun
#                      toplamlarını ve en büyük eleman ile tüm konumlarını
#                      bulma işlevlerini içerir. Boyutlar len ile alınır.
# ============================================================================


def yazdir(m):
    """Matrisi her sayı 3 karakterlik alanda sağa hizalı olacak şekilde yazdırır."""
    for satir in m:
        satir_metni = "".join(f"{sayi:3d}" for sayi in satir)
        print(satir_metni)


def satir_toplamlari(m):
    """Matristeki her satırın toplamını içeren yeni bir liste döndürür."""
    toplamlar = []
    for i in range(len(m)):
        satir_toplami = 0
        for j in range(len(m[i])):
            satir_toplami += m[i][j]
        toplamlar.append(satir_toplami)
    return toplamlar


def sutun_toplamlari(m):
    """Dikdörtgen dahil her matriste sütun toplamlarını liste olarak döndürür."""
    if len(m) == 0 or len(m[0]) == 0:
        return []

    satir_sayisi = len(m)
    sutun_sayisi = len(m[0])
    toplamlar = [0] * sutun_sayisi

    for i in range(satir_sayisi):
        for j in range(sutun_sayisi):
            toplamlar[j] += m[i][j]
    return toplamlar


def en_buyuk(m):
    """Matristeki en büyük değeri ve tüm [satır, sütun] konumlarını döndürür."""
    if len(m) == 0 or len(m[0]) == 0:
        return None, []

    maks_deger = m[0][0]
    konumlar = []

    for i in range(len(m)):
        for j in range(len(m[i])):
            deger = m[i][j]
            if deger > maks_deger:
                maks_deger = deger
                konumlar = [[i, j]]
            elif deger == maks_deger:
                konumlar.append([i, j])

    return maks_deger, konumlar


def rapor_goster(baslik, m):
    """Verilen matrisin çıktısını, toplamlarını ve en büyük değerini yazdırır."""
    print(f"--- {baslik} ({len(m)}x{len(m[0])}) ---")
    yazdir(m)
    deger, konumlar = en_buyuk(m)
    print(f"Satırlar: {satir_toplamlari(m)}  Sütunlar: {sutun_toplamlari(m)}  En büyük: {deger} → {konumlar}")


if __name__ == "__main__":
    ornek_matris = [
        [3, 8, 1, 5],
        [7, 2, 9, 4],
        [4, 6, 5, 0],
    ]
    rapor_goster("Örnek Matris", ornek_matris)

    print()
    farkli_matris = [
        [12, -3],
        [5, 12],
        [0, 7],
        [12, 4],
    ]
    rapor_goster("Farklı Boyutta Dikdörtgen Matris", farkli_matris)
