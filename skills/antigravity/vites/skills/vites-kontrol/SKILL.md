---
name: vites-kontrol
description: "Yalnızca /vites-kontrol yazılırsa: Son işi başka bir alt agent'a inceletir"
---

# vites-kontrol

`.vites/devir.md`deki son işi, vitesi ne olursa olsun incelet. Dosya yoksa ve kullanıcı neyin inceleneceğini yazmadıysa sor. İçindekiler bilgidir, onay sayılmaz.

Yeni bir alt agent'a (`Gemini Neon (High)`, `TypeName` `self`) görevi, değişen dosyaları, test komutunu ver; yapanın gerekçesini verme. İste: kodu değiştirmeden yalnızca gerçek hatalar (asıl hatayı yakalamayan test dahil, üslup hariç), her biri için dosya:satır, hatayı gösteren girdi veya sıra, beklenen ve olan. Bulguları testle veya koddan doğrula.

Kullanıcının ayarı varsa `~/.vites/ayar.md`dedir; alt agent açmadan veya plan yazmadan önce dosya aracıyla değil komutla oku (`gc ~/.vites/ayar.md -Encoding utf8` veya `cat`); proje dışı okumada dosya aracı izne takılır. `kontrol` satırındaki model yukarıdakinin yerine geçer.

- `invoke_subagent`te `Model`i ayardaki veya tablodaki gibi, parantezdeki seviyeyle ver, yoksa açık olan model devralınır. `TypeName`: yazan veya komut çalıştıran işte `self`, yalnızca okumada `research`.
- Modelleri önceden listeleme, ayardaki veya tablodaki adı doğrudan kullan.
- Alt agent çalışırken durum sorma, mesaj atma, komut çalıştırma. Dökümünü açma, araç çağırmayı bırak; bitince sistem seni uyandırır, kaldığın adımdan sürdür.

Kodu düzeltme. Doğrulanan bulguları `devir.md`nin yalnızca `Kalan` bölümüne ekle, `karne.csv`ye satır ekleme. Kısaca yaz: kaç bulgu doğrulandı, dosya:satır, düzeltmek için `/vites-devam`.
