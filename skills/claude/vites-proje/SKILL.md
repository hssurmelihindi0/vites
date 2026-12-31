---
name: vites-proje
description: "🕹️ Proje notunu çıkarır. Yalnızca /vites-proje yazılırsa"
---

# vites-proje

`.vites/proje.md`yi vites 1 alt agent'a (haiku) yazdır, en fazla 30 satır: proje nedir, ana klasörler, dosyalarda görülen test, derleme ve çalıştırma komutları, dokunulmayacaklar, hep vites 3 sayılacak yollar (ödeme, yetki, veri taşıma gibi). Dosya varsa kullanıcının yazdıklarını kelimesi kelimesine koru. Şifre ve anahtar yazma. Kendin araştırma.

Kullanıcının ayarı, varsa burada (yoksa dosyayı arama):

@~/.vites/ayar.md

 Vites 1 satırındaki model yukarıdakinin yerine geçer.

- Agent aracında `model`i her seferinde yaz, yoksa açık olan model devralınır; bu yüzden `fork` da kullanma. `effort` alanı varsa tablodakini ver.
- Alt agent çalışırken durum sorma, mesaj atma, komut çalıştırma, dökümünü açma. Bitince sistem haber verir.

Sonucu kullanıcıya göster; elle düzeltebileceğini söyle.
