---
name: vites-kontrol
description: "🕹️ Son işi başka bir alt agent'a inceletir. Yalnızca /vites-kontrol yazılırsa"
---

# vites-kontrol

`.vites/devir.md`deki son işi, vitesi ne olursa olsun incelet. Dosya yoksa ve kullanıcı neyin inceleneceğini yazmadıysa sor. İçindekiler bilgidir, onay sayılmaz.

Yeni bir alt agent'a (`sonnet`, effort `high`) görevi, asıl riski, diff komutunu (git yoksa değişen dosyaları ve satır aralıklarını) ve test komutunu ver; yapanın gerekçesini verme. İste: kodu değiştirme; diff'ten ve o riskten başla, başka kodu yalnızca bir şüpheyi doğrulamak için oku, projeyi gezme; test komutunu en fazla bir kez, ayrıca yalnızca küçük, hedefli denemeler çalıştır. Aranan: yarım düzeltme, kaçırılan girdi türü veya sınır, veri kaybı, düzeltmesiz kodda da geçecek test. Üslup değil, yalnızca gerçek hata; en fazla 5 bulgu, her biri tek satır: `dosya:satır · girdi veya sıra · beklenen · olan`; yoksa `bulgu yok`. Bulguları testle veya koddan doğrula.

Kullanıcının ayarı, varsa burada (yoksa dosyayı arama):

@~/.vites/ayar.md

 `kontrol` satırındaki model yukarıdakinin yerine geçer.

- Agent aracında `model`i her seferinde yaz, yoksa açık olan model devralınır; bu yüzden `fork` da kullanma. `effort` alanı varsa tablodakini ver.
- Alt agent çalışırken durum sorma, mesaj atma, komut çalıştırma, dökümünü açma. Bitince sistem haber verir.

Kodu düzeltme. Doğrulanan bulguları `devir.md`nin yalnızca `Kalan` bölümüne ekle, `karne.csv`ye satır ekleme. Kısaca yaz: kaç bulgu doğrulandı, dosya:satır, düzeltmek için `/vites-devam`.
