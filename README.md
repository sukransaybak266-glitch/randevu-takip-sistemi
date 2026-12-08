# Python ile Randevu Takip Sistemi

## Proje
Sağlıklı yaşam kompleksi için terminal üzerinden çalışan randevu ve gelir takip programı.

## Gereksinimler
- Python 3
- NumPy
- Pandas

## Kurulum
Terminali proje klasöründe açın ve şu komutu çalıştırın:

```bash
pip install -r requirements.txt
```

## Çalıştırma

```bash
python main.py
```

`main.py` ve `randevular.json` aynı klasörde bulunmalıdır. JSON dosyası programın randevuları kalıcı olarak sakladığı dosyadır.

## Özellikler
- Randevu ekleme, listeleme ve müşteri adına göre arama
- Randevu iptal etme ve tamamlandı olarak işaretleme
- Aynı tarih ve saatte iki aktif randevu oluşturulmasını engelleme
- JSON ile kayıtları saklama
- NumPy ile tamamlanan hizmetlerin ortalama ücretini hesaplama
- Pandas ile hizmet türlerine göre gelir ve kâr raporu

## Ücret ve maliyet varsayımları
Hizmet ücretleri ve maliyetleri `main.py` içindeki `HIZMETLER` sözlüğünde örnek olarak belirlenmiştir. İstenirse değiştirilebilir. Kâr yüzdesi, `kâr / gelir * 100` formülüyle hesaplanır.

## Önemli
İlk kez çalıştırıldığında `randevular.json` dosyası yoksa program 20 örnek randevu oluşturur. Mevcut JSON dosyanız varsa içindeki kayıtlar yüklenir.
