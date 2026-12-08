import json
from pathlib import Path
from datetime import datetime
import numpy as np
import pandas as pd

DOSYA = Path("randevular.json")

# Hizmet ücretleri ve tahmini maliyetleri (TL)
HIZMETLER = {
    "Masaj": {"ucret": 1000, "maliyet": 400},
    "Cilt Bakimi": {"ucret": 800, "maliyet": 300},
    "Spor": {"ucret": 500, "maliyet": 200},
    "Sauna": {"ucret": 600, "maliyet": 250},
}


class Kisi:
    """Müşteriye ait temel bilgileri tutar."""

    def __init__(self, musteri_adi):
        self.musteri_adi = musteri_adi


class Randevu(Kisi):
    """Kisi sınıfından kalıtım alır; randevu bilgilerini de tutar."""

    def __init__(self, randevu_id, musteri_adi, tarih, saat, hizmet,
                 ucret, maliyet, durum="Aktif"):
        super().__init__(musteri_adi)
        self.randevu_id = randevu_id
        self.tarih = tarih
        self.saat = saat
        self.hizmet = hizmet
        self.ucret = ucret
        self.maliyet = maliyet
        self.durum = durum

    def sozluk_yap(self):
        """Nesneyi JSON'a kaydedilebilecek sözlüğe dönüştürür."""
        return {
            "randevu_id": self.randevu_id,
            "musteri_adi": self.musteri_adi,
            "tarih": self.tarih,
            "saat": self.saat,
            "hizmet": self.hizmet,
            "ucret": self.ucret,
            "maliyet": self.maliyet,
            "durum": self.durum
        }


def ornek_randevulari_olustur():
    """İlk çalıştırmada kullanılacak 20 örnek randevuyu oluşturur."""
    ornekler = [
        ("Ahmet Yilmaz", "2026-11-20", "09:00", "Masaj", "Tamamlandı"),
        ("Ayse Demir", "2026-11-21", "10:00", "Cilt Bakimi", "Tamamlandı"),
        ("Mehmet Kaya", "2026-11-22", "11:00", "Spor", "Tamamlandı"),
        ("Zeynep Celik", "2026-11-23", "12:00", "Sauna", "Tamamlandı"),
        ("Can Aydin", "2026-11-24", "13:00", "Masaj", "Tamamlandı"),
        ("Elif Sahin", "2026-11-25", "14:00", "Cilt Bakimi", "Tamamlandı"),
        ("Burak Arslan", "2026-11-26", "15:00", "Spor", "Tamamlandı"),
        ("Merve Kurt", "2026-11-27", "09:00", "Sauna", "Tamamlandı"),
        ("Emre Oz", "2026-11-28", "10:00", "Masaj", "Tamamlandı"),
        ("Derya Yildiz", "2026-11-29", "11:00", "Cilt Bakimi", "Tamamlandı"),
        ("Ali Koc", "2026-12-02", "09:00", "Spor", "Aktif"),
        ("Ece Acar", "2026-12-02", "10:00", "Masaj", "Aktif"),
        ("Murat Polat", "2026-12-03", "11:00", "Sauna", "Aktif"),
        ("Seda Tas", "2026-12-03", "12:00", "Cilt Bakimi", "Aktif"),
        ("Okan Gunes", "2026-12-04", "13:00", "Masaj", "Aktif"),
        ("Irem Yalcin", "2026-12-04", "14:00", "Spor", "Aktif"),
        ("Deniz Ak", "2026-12-05", "15:00", "Sauna", "Aktif"),
        ("Bora Eren", "2026-12-05", "16:00", "Cilt Bakimi", "Aktif"),
        ("Selin Cevik", "2026-12-06", "09:00", "Masaj", "Aktif"),
        ("Kerem Aslan", "2026-12-06", "10:00", "Spor", "Aktif"),
    ]
    kayitlar = []
    for sira, (ad, tarih, saat, hizmet, durum) in enumerate(ornekler, start=1):
        bilgi = HIZMETLER[hizmet]
        r = Randevu(sira, ad, tarih, saat, hizmet,
                    bilgi["ucret"], bilgi["maliyet"], durum)
        kayitlar.append(r.sozluk_yap())
    return kayitlar


def dosyadan_yukle():
    """JSON dosyası varsa kayıtları yükler; yoksa 20 örnek kayıt oluşturur."""
    if not DOSYA.exists():
        kayitlar = ornek_randevulari_olustur()
        dosyaya_kaydet(kayitlar)
        return kayitlar

    try:
        with DOSYA.open("r", encoding="utf-8") as dosya:
            return json.load(dosya)
    except (json.JSONDecodeError, OSError):
        print("Uyari: JSON dosyasi okunamadi. Bos listeyle devam ediliyor.")
        return []


def dosyaya_kaydet(randevular):
    """Bütün randevuları JSON dosyasına kaydeder."""
    with DOSYA.open("w", encoding="utf-8") as dosya:
        json.dump(randevular, dosya, ensure_ascii=False, indent=4)


def sonraki_id(randevular):
    if not randevular:
        return 1
    return max(r["randevu_id"] for r in randevular) + 1


def tarih_saat_kontrol(tarih, saat):
    datetime.strptime(tarih, "%Y-%m-%d")
    datetime.strptime(saat, "%H:%M")


def randevu_ekle(randevular):
    print("\n--- RANDEVU EKLE ---")
    ad = input("Musteri adi: ").strip()
    if not ad:
        print("Musteri adi bos birakilamaz.")
        return

    tarih = input("Tarih (YYYY-AA-GG, ornek 2026-12-10): ").strip()
    saat = input("Saat (SS:DD, ornek 14:00): ").strip()

    try:
        tarih_saat_kontrol(tarih, saat)
    except ValueError:
        print("Hatali tarih veya saat girdiniz.")
        return

    print("\nHizmetler:")
    for hizmet, bilgi in HIZMETLER.items():
        print(f"- {hizmet}: {bilgi['ucret']} TL")

    hizmet = input("Secilen hizmetin adi: ").strip().title()
    if hizmet not in HIZMETLER:
        print("Boyle bir hizmet bulunamadi.")
        return

    # Aynı tarih ve saatte yalnızca bir aktif randevu olabilir.
    for r in randevular:
        if (r["tarih"] == tarih and r["saat"] == saat
                and r["durum"] == "Aktif"):
            print("Bu tarih ve saatte baska bir aktif randevu var.")
            return

    bilgi = HIZMETLER[hizmet]
    yeni = Randevu(sonraki_id(randevular), ad, tarih, saat, hizmet,
                   bilgi["ucret"], bilgi["maliyet"])
    randevular.append(yeni.sozluk_yap())
    dosyaya_kaydet(randevular)
    print("Randevu basariyla eklendi.")


def randevulari_listele(randevular):
    print("\n--- RANDEVU LISTESI ---")
    if not randevular:
        print("Kayitli randevu yok.")
        return

    for r in sorted(randevular, key=lambda x: (x["tarih"], x["saat"])):
        print(
            f"ID: {r['randevu_id']} | {r['musteri_adi']} | "
            f"{r['tarih']} {r['saat']} | {r['hizmet']} | "
            f"{r['ucret']} TL | Durum: {r['durum']}"
        )


def randevu_ara(randevular):
    ad = input("Aranacak musteri adi: ").strip().casefold()
    bulunanlar = [r for r in randevular
                  if ad in r["musteri_adi"].casefold()]
    if not bulunanlar:
        print("Bu isimle eslesen randevu bulunamadi.")
        return
    for r in bulunanlar:
        print(f"ID: {r['randevu_id']} | {r['musteri_adi']} | "
              f"{r['tarih']} {r['saat']} | {r['hizmet']} | {r['durum']}")


def id_ile_randevu_bul(randevular):
    try:
        randevu_id = int(input("Islem yapilacak randevunun ID numarasi: "))
    except ValueError:
        print("ID sayi olmalidir.")
        return None

    for r in randevular:
        if r["randevu_id"] == randevu_id:
            return r
    print("Bu ID ile randevu bulunamadi.")
    return None


def randevu_iptal(randevular):
    print("\n--- RANDEVU IPTAL ---")
    r = id_ile_randevu_bul(randevular)
    if r is None:
        return
    if r["durum"] != "Aktif":
        print("Yalnizca aktif randevular iptal edilebilir.")
        return
    r["durum"] = "Iptal"
    dosyaya_kaydet(randevular)
    print("Randevu iptal edildi.")


def randevu_tamamla(randevular):
    print("\n--- RANDEVU TAMAMLA ---")
    r = id_ile_randevu_bul(randevular)
    if r is None:
        return
    if r["durum"] != "Aktif":
        print("Yalnizca aktif randevular tamamlanabilir.")
        return
    r["durum"] = "Tamamlandı"
    dosyaya_kaydet(randevular)
    print("Randevu tamamlandi.")


def gelir_kar_hesapla(randevular):
    tamamlanan = [r for r in randevular if r["durum"] == "Tamamlandı"]
    if not tamamlanan:
        print("Gelir hesaplamak icin tamamlanmis randevu yok.")
        return

    gelir = sum(r["ucret"] for r in tamamlanan)
    maliyet = sum(r["maliyet"] for r in tamamlanan)
    kar = gelir - maliyet
    kar_yuzdesi = (kar / gelir * 100) if gelir else 0

    ucretler = np.array([r["ucret"] for r in tamamlanan])
    ortalama = np.mean(ucretler)

    print("\n--- GELIR VE KAR RAPORU ---")
    print(f"Tamamlanan randevu sayisi: {len(tamamlanan)}")
    print(f"Toplam gelir: {gelir:.2f} TL")
    print(f"Toplam maliyet: {maliyet:.2f} TL")
    print(f"Toplam kar: {kar:.2f} TL")
    print(f"Kar yuzdesi (kar / gelir): %{kar_yuzdesi:.2f}")
    print(f"Ortalama hizmet ucreti (NumPy): {ortalama:.2f} TL")

    # Pandas ile hizmet türlerine göre randevu, gelir ve kâr raporu.
    df = pd.DataFrame(tamamlanan)
    rapor = df.groupby("hizmet").agg(
        tamamlanan_randevu=("randevu_id", "count"),
        gelir=("ucret", "sum"),
        maliyet=("maliyet", "sum")
    )
    rapor["kar"] = rapor["gelir"] - rapor["maliyet"]
    print("\nHizmet turune gore rapor (Pandas):")
    print(rapor.to_string())


def menu_goster():
    print("\n========== RANDEVU TAKIP SISTEMI ==========")
    print("1 - Randevu Ekle")
    print("2 - Randevulari Listele")
    print("3 - Randevu Ara")
    print("4 - Randevu Iptal Et")
    print("5 - Randevu Tamamla")
    print("6 - Gelir / Kar Hesapla")
    print("0 - Cikis")


def main():
    randevular = dosyadan_yukle()
    print("Randevu Takip Sistemine Hos Geldiniz!")
    print(f"{len(randevular)} randevu kaydi yuklendi.")

    while True:
        menu_goster()
        secim = input("Yapmak istediginiz islemi secin: ").strip()

        if secim == "1":
            randevu_ekle(randevular)
        elif secim == "2":
            randevulari_listele(randevular)
        elif secim == "3":
            randevu_ara(randevular)
        elif secim == "4":
            randevu_iptal(randevular)
        elif secim == "5":
            randevu_tamamla(randevular)
        elif secim == "6":
            gelir_kar_hesapla(randevular)
        elif secim == "0":
            print("Programdan cikiliyor. Gorusuruz!")
            break
        else:
            print("Gecersiz secim. Lutfen 0-6 arasinda bir sayi girin.")


if __name__ == "__main__":
    main()
