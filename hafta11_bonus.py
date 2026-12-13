# ============================================================================
# Hafta 11 Laboratuvarı - Bonus: Tkinter XOX Oyunu
# Öğrenci Adı Soyadı : Esma Yıldırım
# Öğrenci Numarası   : 20253004004
# Ders               : Python ile Programlama
# Tarih              : 13.12.2026
# Açıklama           : Hafta 9 Tkinter bilgisiyle 3 x 3 düğmeli XOX oyunu.
#                      Tahtayı iki boyutlu listede tutar, 8 hat kontrolüyle
#                      kazanan veya beraberliği messagebox ile duyurur.
# ============================================================================

import tkinter as tk
from tkinter import messagebox


class XOXOyunu:
    """İki boyutlu liste tabanlı 3 x 3 XOX oyunu Tkinter arayüz sınıfı."""

    def __init__(self):
        """Ana pencereyi, tahta matrisini ve arayüz bileşenlerini oluşturur."""
        self.pencere = tk.Tk()
        self.pencere.title("XOX Oyunu")
        self.pencere.resizable(False, False)

        self.boyut = 3
        self.sira = "X"
        self.oyun_bitti = False
        self.tahta = [[""] * self.boyut for _ in range(self.boyut)]
        self.dugmeler = [[None] * self.boyut for _ in range(self.boyut)]

        self.durum_var = tk.StringVar(value="Sıra: X")
        self.bilesenleri_olustur()

    def bilesenleri_olustur(self):
        """Durum etiketini, 3 x 3 oyun düğmelerini ve sıfırlama düğmesini yerleştirir."""
        tk.Label(
            self.pencere,
            textvariable=self.durum_var,
            font=("Helvetica", 13, "bold"),
        ).grid(row=0, column=0, columnspan=self.boyut, pady=(10, 6))

        for i in range(len(self.tahta)):
            for j in range(len(self.tahta[i])):
                dugme = tk.Button(
                    self.pencere,
                    text="",
                    width=5,
                    height=2,
                    font=("Helvetica", 18, "bold"),
                    command=lambda satir=i, sutun=j: self.hucre_tikla(satir, sutun),
                )
                dugme.grid(row=i + 1, column=j, padx=4, pady=4)
                self.dugmeler[i][j] = dugme

        tk.Button(
            self.pencere,
            text="Yeni Oyun",
            font=("Helvetica", 11),
            command=self.oyunu_sifirla,
        ).grid(row=self.boyut + 1, column=0, columnspan=self.boyut, pady=(8, 12))

    def hucre_tikla(self, satir, sutun):
        """Boş hücreye tıklandığında mevcut oyuncunun işaretini koyar ve durumu denetler."""
        if self.oyun_bitti or self.tahta[satir][sutun] != "":
            return

        self.tahta[satir][sutun] = self.sira
        self.dugmeler[satir][sutun].config(text=self.sira)

        kazanan = self.kazanan_kontrol()
        if kazanan is not None:
            self.oyun_bitti = True
            self.durum_var.set(f"Kazanan: {kazanan}")
            messagebox.showinfo("Oyun Bitti", f"Tebrikler! {kazanan} kazandı.")
            return

        if self.tahta_dolu_mu():
            self.oyun_bitti = True
            self.durum_var.set("Berabere!")
            messagebox.showinfo("Oyun Bitti", "Oyun berabere bitti.")
            return

        self.sira = "O" if self.sira == "X" else "X"
        self.durum_var.set(f"Sıra: {self.sira}")

    def kazanan_kontrol(self):
        """8 hattı (satırlar, sütunlar ve iki köşegen) kontrol ederek kazananı döndürür."""
        n = len(self.tahta)

        # 3 satır ve 3 sütun kontrolü
        for i in range(n):
            if self.tahta[i][0] != "" and all(
                self.tahta[i][j] == self.tahta[i][0] for j in range(n)
            ):
                return self.tahta[i][0]

            if self.tahta[0][i] != "" and all(
                self.tahta[j][i] == self.tahta[0][i] for j in range(n)
            ):
                return self.tahta[0][i]

        # Ana köşegen ve ters köşegen kontrolü
        if self.tahta[0][0] != "" and all(
            self.tahta[i][i] == self.tahta[0][0] for i in range(n)
        ):
            return self.tahta[0][0]

        if self.tahta[0][n - 1] != "" and all(
            self.tahta[i][n - 1 - i] == self.tahta[0][n - 1] for i in range(n)
        ):
            return self.tahta[0][n - 1]

        return None

    def tahta_dolu_mu(self):
        """Tahtada hiç boş hücre kalmadığında True döndürür."""
        for i in range(len(self.tahta)):
            for j in range(len(self.tahta[i])):
                if self.tahta[i][j] == "":
                    return False
        return True

    def oyunu_sifirla(self):
        """Tahtayı, düğmeleri ve sırayı başlangıç durumuna döndürür."""
        self.sira = "X"
        self.oyun_bitti = False
        self.tahta = [[""] * self.boyut for _ in range(self.boyut)]
        self.durum_var.set("Sıra: X")
        for i in range(len(self.dugmeler)):
            for j in range(len(self.dugmeler[i])):
                self.dugmeler[i][j].config(text="")

    def calistir(self):
        """Tkinter ana olay döngüsünü başlatır."""
        self.pencere.mainloop()


if __name__ == "__main__":
    oyun = XOXOyunu()
    oyun.calistir()
