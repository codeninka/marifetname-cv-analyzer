# İlm-i Sima (Fizyonomi) Analiz Motoru v1

Erzurumlu İbrahim Hakkı'nın *Marifetname* adlı eserindeki fizyonomi (İlm-i Sima) kurallarını baz alarak insan yüzü üzerinde deterministik (kurallı ve nesnel) mizaç analizi yapan Python tabanlı görüntü işleme aracıdır.

## Özellikler (v1)

- **Gelişmiş Yüz Taraması:** MediaPipe FaceMesh (468 nokta) ile alın, kaş, göz aralığı, burun, çene ve yüz ovali analizi.
- **Niteliksel Çıkarımlar:** OpenCV renk uzayı (HSV) ve Canny Edge algoritmaları kullanılarak;
  - Ten Rengi (Açık, Buğday, Esmer)
  - Göz Rengi (Açık, Koyu)
  - Alın Kırışıklığı (Yok/Az, Belirgin)
- **Mizaç Puanlaması:** İbrahim Hakkı'nın tanımladığı 4 temel mizaç grubuna (Demevî, Safravî, Balgamî, Sevdavî) dayalı skorlama sistemi.
- **Sıfır Halüsinasyon:** LLM kullanılmaz, matematiksel eşiklere (threshold) dayalı %100 tekrarlanabilir (deterministik) analiz sunar.

## Kurulum ve Çalıştırma

Proje sanal bir ortamda çalışacak şekilde yapılandırılmıştır.

```bash
# 1. Sanal ortamı oluşturun ve aktif edin
python3 -m venv venv
source venv/bin/activate

# 2. Gereksinimleri yükleyin
pip install -r requirements.txt

# 3. Analizi başlatın (Otomatik olarak Masaüstündeki en son fotoğrafı alır)
python main.py
```

## Proje Yapısı

- `src/face_analyzer.py`: MediaPipe ve OpenCV ile matematiksel ve piksel tabanlı yüz ölçümleri.
- `src/marifetname_rules.py`: Eşik tabanlı fizyonomi kural motoru.
- `src/report_formatter.py`: Komut satırı (CLI) için renkli tablo oluşturucu.
- `tests/`: Geliştirilen özelliklerin doğruluk testleri (`pytest`).

## Notlar
- Analiz sonuçları tamamen geleneksel metinlere dayanmaktadır.
- Fotoğrafın önden ve aydınlık bir ortamda çekilmiş olması, eşik değerlerinin doğruluğu açısından kritiktir.
