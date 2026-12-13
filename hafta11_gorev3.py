# ============================================================================
# Hafta 11 Laboratuvarı - Görev 3: Sihirli Kare
# Öğrenci Adı Soyadı : Esma Yıldırım
# Öğrenci Numarası   : 20253004004
# Ders               : Python ile Programlama
# Tarih              : 13.12.2026
# Açıklama           : Verilen kare matrisin sihirli kare olup olmadığını
#                      denetleyen sihirli_mi(m) ve tek n değerleri için Siyam
#                      yöntemiyle sihirli kare üreten siyam(n) fonksiyonları.
# ============================================================================


def sihirli_mi(m):
    """Matriste 1..n^2 sayılarının birer kez geçmesini ve tüm hat toplamlarını denetler."""
    n = len(m)
    if n == 0:
        return False

    for satir in m:
        if len(satir) != n:
            return False

    # 1 .. n^2 arasındaki her sayının tam olarak bir kez bulunduğunu denetle
    goruldu = [False] * (n * n + 1)
    for i in range(n):
        for j in range(n):
            deger = m[i][j]
            if not isinstance(deger, int) or isinstance(deger, bool):
                return False
            if deger < 1 or deger > n * n or goruldu[deger]:
                return False
            goruldu[deger] = True

    sihirli_sabit = n * (n * n + 1) // 2

    # Satır ve sütun toplamlarını denetle
    for i in range(n):
        satir_toplam = 0
        sutun_toplam = 0
        for j in range(n):
            satir_toplam += m[i][j]
            sutun_toplam += m[j][i]
        if satir_toplam != sihirli_sabit or sutun_toplam != sihirli_sabit:
            return False

    # Ana köşegen ve ters köşegen toplamlarını denetle
    ana_kosegen = 0
    ters_kosegen = 0
    for i in range(n):
        ana_kosegen += m[i][i]
        ters_kosegen += m[i][n - 1 - i]

    return ana_kosegen == sihirli_sabit and ters_kosegen == sihirli_sabit


def siyam(n):
    """Tek n için Siyam yöntemiyle n x n sihirli kare üretir; geçersiz n için None döner."""
    if n < 1 or n % 2 == 0:
        return None

    kare = [[0] * n for _ in range(n)]
    satir = 0
    sutun = n // 2

    for sayi in range(1, n * n + 1):
        kare[satir][sutun] = sayi
        yeni_satir = (satir - 1) % n
        yeni_sutun = (sutun + 1) % n

        if kare[yeni_satir][yeni_sutun] != 0:
            satir = (satir + 1) % n
        else:
            satir = yeni_satir
            sutun = yeni_sutun

    return kare


def kare_yazdir(m):
    """Sihirli kareyi hizalı biçimde ekrana yazdırır."""
    for satir in m:
        print("".join(f"{sayi:4d}" for sayi in satir))


if __name__ == "__main__":
    ornek = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
    print("sihirli_mi([[2, 7, 6], [9, 5, 1], [4, 3, 8]]) →", sihirli_mi(ornek))

    sihirli_olmayan = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    print("sihirli_mi([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) →", sihirli_mi(sihirli_olmayan))

    for boyut in (3, 5, 7):
        kare = siyam(boyut)
        sabit = boyut * (boyut * boyut + 1) // 2
        print(f"\nsiyam({boyut}), her hat toplamı {sabit}, sihirli_mi → {sihirli_mi(kare)}")
        kare_yazdir(kare)
