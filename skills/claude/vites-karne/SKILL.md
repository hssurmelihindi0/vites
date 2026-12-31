---
name: vites-karne
description: "🕹️ Modellerin başarı kaydını özetler. Yalnızca /vites-karne yazılırsa"
allowed-tools: Read(~/.vites/**), Edit(~/.vites/**)
---

# vites-karne

`.vites/karne.csv`yi tek komutla kendin oku, alt agent açma. Vites ve model başına iş, kalan ve büyüyen sayısını, çapraz kontrolün kaç işte hata bulduğunu küçük bir tabloda yaz. Dosya yoksa henüz kayıt olmadığını söyle.

Ana oturumun kendi yaptığı iş yarım kalmadıkça veya vites 3'e büyümedikçe kayda girmez: sayılar kayıt sayısıdır, özellikle vites 2 ve 3'te başarı oranı değildir; bunu tablonun altında bir satırla söyle.

Toplam kayıt 10'dan azsa `yorum için az` notu ekle; aşağıdaki öneri yine geçerlidir.

Sonra dosyanın tamamında her platform, vites ve model için son 10 kayda (azsa hepsine) bak. Hata: `kaldi` satırı; üst vitesteki `buyudu=evet` işin bu viteste `kaldi` satırı yoksa o da (aynı işi iki kez sayma). Hata 3 veya fazlaysa kalan işlerin ortak türünü `is` sütunundan adıyla söyle ve somut öneri yap: o vitese hangi model (genelde üst vitesinki), `(evet / hayır)`. Ayarda `Reddedildi: <platform> <vites> <model>` olanı yeniden sorma.

Kullanıcının ayarı, varsa burada (yoksa dosyayı arama):

@~/.vites/ayar.md

 Bu platformun sütunu `claude`. Onaysız hiçbir şeyi değiştirme, skill dosyalarına dokunma, vites ekleme. `evet`: yalnızca o platformun o vites hücresini değiştir (ayar dosyası yoksa `vites-ayar`daki içerikle oluştur). `hayır`: ayara `- Reddedildi: <platform> <vites> <model>` satırını ekle.
