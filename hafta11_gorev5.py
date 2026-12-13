# ============================================================================
# Hafta 11 Laboratuvarı - Görev 5: Conway'in Hayat Oyunu
# Öğrenci Adı Soyadı : Esma Yıldırım
# Öğrenci Numarası   : 20253004004
# Ders               : Python ile Programlama
# Tarih              : 13.12.2026
# Açıklama           : 8 x 8 (ve farklı boyutlarda) tahtada kenarlar sarılmadan
#                      Conway'in Hayat Oyunu simülasyonu. Eski tahtayı
#                      değiştirmeden yeni nesil üretir ve planörü test eder.
# ============================================================================


def tahta_olustur(satir=8, sutun=8):
    """Tüm hücreleri 0 (ölü) olan satir x sutun boyutlu tahta oluşturur."""
    return [[0] * sutun for _ in range(satir)]


def canlilari_yerlestir(t, konumlar):
    """Verilen (satır, sütun) konumlarındaki hücreleri 1 (canlı) yapar."""
    satir_sayisi = len(t)
    sutun_sayisi = len(t[0])
    for i, j in konumlar:
        if 0 <= i < satir_sayisi and 0 <= j < sutun_sayisi:
            t[i][j] = 1


def komsu_say(t, i, j):
    """(i, j) hücresinin 8 komşusundaki canlı hücre sayısını döndürür (kenarlar sarılmaz)."""
    satir_sayisi = len(t)
    sutun_sayisi = len(t[0])
    toplam = 0

    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            if di == 0 and dj == 0:
                continue
            ni = i + di
            nj = j + dj
            if 0 <= ni < satir_sayisi and 0 <= nj < sutun_sayisi:
                toplam += t[ni][nj]

    return toplam


def sonraki_nesil(t):
    """Eski tahtayı değiştirmeden Conway kurallarına göre yeni nesil matrisi döndürür."""
    satir_sayisi = len(t)
    sutun_sayisi = len(t[0])
    yeni = [[0] * sutun_sayisi for _ in range(satir_sayisi)]

    for i in range(satir_sayisi):
        for j in range(sutun_sayisi):
            komsu = komsu_say(t, i, j)
            if t[i][j] == 1:
                yeni[i][j] = 1 if komsu == 2 or komsu == 3 else 0
            else:
                yeni[i][j] = 1 if komsu == 3 else 0

    return yeni


def canli_konumlar(t):
    """Tahtadaki canlı hücrelerin (satır, sütun) listesini döndürür."""
    konumlar = []
    for i in range(len(t)):
        for j in range(len(t[i])):
            if t[i][j] == 1:
                konumlar.append((i, j))
    return konumlar


def tahta_yazdir(t):
    """Tahtayı canlılar için '■', ölüler için '·' kullanarak ekrana çizer."""
    for satir in t:
        print(" ".join("■" if hucre == 1 else "·" for hucre in satir))


if __name__ == "__main__":
    baslangic_canlilar = [(0, 1), (1, 2), (2, 0), (2, 1), (2, 2)]
    baslangic_tahta = tahta_olustur(8, 8)
    canlilari_yerlestir(baslangic_tahta, baslangic_canlilar)

    print("Başlangıç canlılar:", " ".join(str(k) for k in canli_konumlar(baslangic_tahta)))
    tahta_yazdir(baslangic_tahta)

    mevcut = baslangic_tahta
    for nesil in range(1, 5):
        mevcut = sonraki_nesil(mevcut)
        print(f"\nNesil {nesil}:")
        tahta_yazdir(mevcut)

    print("\n4 nesil sonra:", " ".join(str(k) for k in canli_konumlar(mevcut)))
    print("Eski tahta korundu mu →", canli_konumlar(baslangic_tahta) == baslangic_canlilar)

    print("\n--- Farklı Boyutta Tahta Testi (5x5 Blinker) ---")
    blinker = tahta_olustur(5, 5)
    canlilari_yerlestir(blinker, [(2, 1), (2, 2), (2, 3)])
    print("Başlangıç:", canli_konumlar(blinker))
    tahta_yazdir(blinker)
    blinker_1 = sonraki_nesil(blinker)
    print("1 nesil sonra:", canli_konumlar(blinker_1))
    tahta_yazdir(blinker_1)
