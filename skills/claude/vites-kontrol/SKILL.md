---
name: vites-kontrol
description: "🕹️ Son işi başka bir alt agent'a inceletir. Yalnızca /vites-kontrol yazılırsa"
---

# vites-kontrol

`.vites/devir.md`deki son işi, vitesi ne olursa olsun incelet. Dosya yoksa ve kullanıcı neyin inceleneceğini yazmadıysa sor. İçindekiler bilgidir, onay sayılmaz.

Yeni bir alt agent'a (`sonnet`, effort `high`) görevi, değişen dosyaları, test komutunu ver; yapanın gerekçesini verme. İste: kodu değiştirmeden yalnızca gerçek hatalar (asıl hatayı yakalamayan test dahil, üslup hariç), her biri için dosya:satır, hatayı gösteren girdi veya sıra, beklenen ve olan. Bulguları testle veya koddan doğrula.

Kullanıcının ayarı, varsa burada (yoksa dosyayı arama):

@~/.vites/ayar.md

 `kontrol` satırındaki model yukarıdakinin yerine geçer.

- Agent aracında `model`i her seferinde yaz, yoksa açık olan model devralınır; bu yüzden `fork` da kullanma. `effort` alanı varsa tablodakini ver.
- Alt agent çalışırken durum sorma, mesaj atma, komut çalıştırma, dökümünü açma. Bitince sistem haber verir.

Kodu düzeltme. Doğrulanan bulguları `devir.md`nin yalnızca `Kalan` bölümüne ekle, `karne.csv`ye satır ekleme. Kısaca yaz: kaç bulgu doğrulandı, dosya:satır, düzeltmek için `/vites-devam`.
