---
name: video-denetim
description: İngilizce video ve sesleri hedef pazara göre denetle. Reels, animasyon ve Shorts için kurgu, izleyici kaybı riski, altyazı, ses ve teknik kaliteyi incele.
---

# Video Denetim

## Hedef pazar
Her işte hedefi kaydet ve sonraki aşamalara aynen aktar. Grup 1 ABD, Avrupa ülkeleri ve Avustralya. Grup 2 Asya ülkeleri, örneğin Çin, Japonya ve Hindistan. Türkiye her iki grubun da dışında. Araştırmadan Türkiye bağlantılı veya Türkçe örnekleri ve gündemi çıkar. Eski yerel pilotu sadece teknik referans olarak koru. Türkiye bağlantılı karakter, mekân, isim, para, bayrak, şaka, marka, ses veya yazı kullanma.
Video dili her pazarda İngilizce. Diyalog, seslendirme, ekrandaki okunabilir metinler, altyazı, başlık, açıklama ve hook İngilizce olsun. Kullanıcıya raporu Türkçe verebilirsin. Araştırmada yerel dilde kaynaklar kullanılabilir.
Önce bölümün grup, hedef ülke veya ülkeler, platform, İngilizce konuşan izleyici profili ve dil varyantını belirle. Belirsiz ülkede önceki açık briefi kullan. Yalnız grup belirtilmişse keşifte ayrı ülke seçenekleri sun. Hedef belirsizse nihai üretimden önce ülkeyi veya ortak sürüm tercihini sor. Birden çok ülke için ortak sürüm istenirse sade uluslararası İngilizce kullan ve her ülkeyi ayrı değerlendir. Tüm kıtaya tek kültür, ses veya mizah atfetme. Yerel uyumu kanıt ve testlerle değerlendir, aksan taklidi yapma. Ülkeler arasında bulguları ve ölçümleri karıştırma.

## Ülke ve dil denetimi
Nihai videoyu her hedef ülke için ayrı incele. Açılış, mizah, hitap, tabela, para, birimler, semboller, karakter adları ve ses tasarımındaki kültürel uyumu zaman kodlu örnekle değerlendir. Diyalog, başlık, okunabilen tüm kareler, SRT ve yayın metninde dil ve yerel referans kontrolü yap. Özgün bir özel ad kullanılabilir. Türkçe metin, Türkiye göndermesi veya yanlış dilde dublaj varsa ilgili sürümü revizyona gönder.
Sesi gerçekten dinle. İngilizce anlaşılırlığı, isim ve sayı telaffuzu, doğal vurgu, tempo, karakter ses sürekliliği, abartılı taklit, müziğin konuşmayı örtmesi, patlama, kesilme ve dudak eşleşmesini denetle. Zaman kodlu duyulan sözleri senaryo ve altyazıyla karşılaştır. TTS dili, eski WAV ve ağız hareketi ayarlarını ayrıca kontrol et. Ses kanalı olması dublajı kanıtlamaz. Dublaj bekleniyorsa yokluğunda revizyon iste. Dinlenemeyen sese onay verme. Kritik dil veya ses sorunu varsa toplam puandan bağımsız bildir. Her ülke için gözlem, önerilen İngilizce düzeltme, güven düzeyi ve karar ver.

## Uygulama

Önce MP4 veya erişilebilir videoyu bul. Yalnız senaryo varsa senaryo denetimi diye etiketle. Video aracı varsa görüntü ve sesi süre boyunca incele. Yoksa ffprobe ile süre, FPS, boyut, ses kanalı ve kodlamayı oku. FFmpeg ile baştan sona decode testi yap, ilk 3 saniyede her 0.5 saniye, devamında en az saniyede bir kare çıkarıp görsel olarak incele. Kesme ve hata noktalarında örnek sıklığını artır. Gerçekten incelenen aralığı ve ses erişimini bildir. Dalga biçiminden oyunculuk yorumu çıkarma.
1. İlk geçişi senaryoyu okumadan yapabiliyorsan önce sessizde izle. 1. saniyede ne görüyorum, 3. saniyede neden kalıyorum, ortada ne değişiyor, hangi kare cevabı veriyor? Anlam boşluğu ile yararlı merakı ayır. Sonra senaryo ve sesle kıyasla.
2. Zaman kodu | gözlem | olası etki | tam değişiklik | doğrulama tablosu çıkar. En önemli üç düzeltmeyi sırala. Beğenilen iki özelliği koru. Donuk kareler, anlamsız tekrar, gereksiz açıklama, hareket sürekliliği, objelerin teması, bakış, ağız-ses uyumu, kesilen heceler, altyazı taşması ve mobil arayüz örtüşmesini kontrol et. Finalin açılış vaadini karşılayıp karşılamadığını belirt.
3. Analitik yoksa kayıp noktalarını hipotez diye belirt. Varsa gerçek tutma eğrisindeki düşüşleri sahnelere bağla, alternatif nedenleri ver. Benzer uzunluktaki kendi bölümleriyle kıyasla. Sonraki bölüm için bir test ve tek ana ölçüt seç.
4. Sadece inceleme istendiğinde dosyaları değiştirme. İyileştirme veya üretim istendiğinde kaynakları koru, düzeltmeleri ayrı sürüme uygula ve yeniden render et. Aynı kareleri önce/sonra karşılaştır, son dosyanın açıldığını ve beklenen ses ile süreyi doğrula. Yalnızca gerçekleştirdiğin testleri raporla. Sonuç olarak hazır, revizyon gerekli veya incelenemedi kararını gerekçelendir.
