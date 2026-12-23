# video-retim · Paydos 01 — Milim

İnegöl'de küçük bir metal atölyesi. Efe'nin kısa kestiği masa ayağını önce kahve fark ediyor. 18 saniyelik dikey animasyonun tüm çizimleri Pillow ile, müzik ve efektleri Python ile üretilir.

## Yerel üretim

Python 3.10+, Pillow, Open Sans ExtraBold veya DejaVu Sans Bold ve libx264/AAC destekli FFmpeg gerekir. Doğrulama için ayrıca ffprobe gerekir. FFmpeg PATH üzerinde bulunamazsa kod `imageio_ffmpeg.get_ffmpeg_exe()` kullanır. Araçlar kuruluysa doğrudan şu komutları çalıştırın. Render ağ kullanmaz.

```bash
bash render.sh preview
bash render.sh final
python3 verify.py 01 preview
python3 verify.py
```

Betik önce `.venv/bin/python`, yoksa `python3` kullanır. Bağımlılıkları ayrı kurmak için `python3 -m venv .venv` ve `.venv/bin/python -m pip install -r requirements.txt` çalıştırın. Bu durumda doğrulama komutlarında da `.venv/bin/python` kullanın. Çevrimdışı pip kurulumu için önceden hazırlanmış paket klasörünü `--no-index --find-links /paketler` ile belirtin. Sistem FFmpeg'i varsa yalnızca Pillow yeterlidir.

| Çıktı | İçerik |
| --- | --- |
| `dist/paydos-01-preview.mp4` | 540 × 960 önizleme |
| `dist/paydos-01.mp4` | 1080 × 1920, 30 FPS, H.264, yuv420p, AAC stereo 48 kHz, faststart |
| `dist/paydos-01.srt` | UTF-8 diyaloglar. Videoya kelime vurgulu altyazı da işlenmiştir. |
| `dist/kareler.jpg` | Final MP4'ten alınmış altı kare. Önizlemede `kareler-preview.jpg` üretilir. |

`verify.py` akış özelliklerini, kare sayısını, her karenin parlaklık aralığını, ses tepe değerini, SRT sürelerini, MP4 içindeki sarı kelime vurgularını ve altyazı alanını denetler. Render sonrası ayrıca kareler görselini, el temaslarını ve damlanın inişini gözle inceleyin.

## Gerçek ses ekleme

Depo kökünde `audio/` klasörü oluşturun. Her repliği başındaki ve sonundaki gereksiz sessizliği keserek ayrı WAV olarak yerleştirin. Sırasıyla `01.wav` Usta, `02.wav` Efe, `03.wav` Usta ve `04.wav` Efe konuşur. Ardından render komutlarını tekrar çalıştırın. Uzun kayıtlar ayrılan süreye hızlandırılarak sığdırılır. Doğal konuşma için JSON içindeki kelime başlangıçlarını ve replik bitişini kayda göre ayarlayın. Ağız pozları ünlü sırasına ve ses şiddetine bağlıdır.

Eksik kayıtlar için varsa yerel `espeak-ng` veya `espeak` Türkçe sesi iki farklı hız ve perdeyle kullanılır. İkisi de yoksa diyaloglar altyazı ve ağız animasyonuyla anlatılır. Bu ortamda yapılan ilk teslimde konuşma kaydı ve eSpeak yoktu. Müzik, metal tıkırtıları, fincan ve damla sesleri sentezlendi.

## Yeni bölüm

1. `episodes/01.json` dosyasını `episodes/02.json` olarak kopyalayın. Başlığı, süreyi, replikleri ve çekim planını değiştirin.
2. `shots` girdileri saniye, plan adı, büyütme ve 540 × 960 tasarım uzayındaki merkez koordinatlarını içerir. Aynı plan adını aynı kamera için kullanın. `rock` masa eğimini, `action` oyuncu hareketlerini, `score` müziği, `frames` artan sırada altı örnek anı belirler.
3. Her repliğin `times` dizisine her kelime için bir başlangıç ve en sona replik bitiş saniyesini girin. `break` ilk satırın kelime sayısıdır. İlk bölümle aynı kayıt adları kullanıldığı için bölüm değiştirirken kayıtları ayrı saklayın.
4. `bash render.sh preview 02`, `bash render.sh final 02` ve `python3 verify.py 02` çalıştırın. Kareler görseli her üretimde yenilenir. Yeni bir olay örgüsü için `scene.py` içindeki mizanseni ve gerekirse `sound.py` içindeki müzikal cümleleri uyarlayın.

`drawing.py` çizim araçlarını, `characters.py` yüz ve eklemleri, `decor.py` atölye ve eşyaları, `scene.py` kadraj ve hareketleri, `sound.py` ses karışımını, `render.py` FFmpeg akışını ve SRT üretimini içerir.

## GitHub üzerinden indirme

Kaynaklar varsayılan dala alındıktan sonra GitHub'da **Actions → Paydos render → Run workflow** yolunu izleyin. Tamamlanan çalışmada **Artifacts → paydos-01** ile ZIP'i indirin. İş akışı yalnızca elle başlatılır. GitHub çalıştırıcısı kurulum sırasında paketleri indirir ve eSpeak NG kurar. Kayıt yoksa bu sürüm geçici Türkçe dublaj içerir. Üretilen `dist/` dosyaları Git geçmişine eklenmez.
