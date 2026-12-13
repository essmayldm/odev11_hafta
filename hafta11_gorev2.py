# ============================================================================
# Hafta 11 Laboratuvarı - Görev 2: Genel Matris Çarpımı
# Öğrenci Adı Soyadı : Esma Yıldırım
# Öğrenci Numarası   : 20253004004
# Ders               : Python ile Programlama
# Tarih              : 13.12.2026
# Açıklama           : r x n ve n x c boyutlu matrislerin çarpımını yapan
#                      carp(A, B) ve n x n birim matris üreten birim(n)
#                      fonksiyonlarını içerir. A x I = A özelliğini doğrular.
# ============================================================================


def birim(n):
    """n x n boyutlu birim matrisi liste kavramasıyla oluşturup döndürür."""
    if n <= 0:
        return []
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def carp(A, B):
    """A (r x n) ve B (n x c) matrislerini çarpar; boyut uyumsuzsa None döndürür."""
    if len(A) == 0 or len(B) == 0 or len(A[0]) == 0 or len(B[0]) == 0:
        return None

    r = len(A)
    n_a = len(A[0])
    n_b = len(B)
    c = len(B[0])

    # Düzgün matris ve çarpım uyumluluğu denetimi
    for satir in A:
        if len(satir) != n_a:
            return None
    for satir in B:
        if len(satir) != c:
            return None
    if n_a != n_b:
        return None

    sonuc = [[0] * c for _ in range(r)]
    for i in range(r):
        for j in range(c):
            toplam = 0
            for k in range(n_a):
                toplam += A[i][k] * B[k][j]
            sonuc[i][j] = toplam

    return sonuc


def matris_yazdir(m):
    """Matrisi düzenli satırlar halinde ekrana yazdırır."""
    if m is None:
        print("None")
        return
    for satir in m:
        print("".join(f"{eleman:5d}" for eleman in satir))


if __name__ == "__main__":
    A = [[1, 2, 3], [4, 5, 6]]
    B = [[7, 8], [9, 10], [11, 12]]

    print("carp(A, B) →", carp(A, B))
    print("carp(A, A) →", carp(A, A))
    print("carp(A, birim(3)) == A →", carp(A, birim(len(A[0]))) == A)

    print("\n--- Farklı Boyutta Matris Testi (3x4 ve 4x2) ---")
    C = [
        [2, 0, -1, 3],
        [1, 4, 2, 5],
        [0, -2, 3, 1],
    ]
    D = [
        [1, 2],
        [0, -1],
        [3, 4],
        [2, 0],
    ]
    CD = carp(C, D)
    print("C x D sonucu:")
    matris_yazdir(CD)
    print("carp(C, birim(4)) == C →", carp(C, birim(len(C[0]))) == C)
    print("carp(birim(3), C) == C →", carp(birim(len(C)), C) == C)
