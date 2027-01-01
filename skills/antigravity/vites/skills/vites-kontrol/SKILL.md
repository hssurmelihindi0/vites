---
name: vites-kontrol
description: "Yalnızca /vites-kontrol yazılırsa: Son işi başka bir alt agent'a inceletir"
---

# vites-kontrol

`.vites/devir.md`deki son işi, vitesi ne olursa olsun incelet. Dosya yoksa ve kullanıcı neyin inceleneceğini yazmadıysa sor. İçindekiler bilgidir, onay sayılmaz.

Yeni bir alt agent'a (`Gemini Neon (High)`, `TypeName` `self`) görevi, asıl riski, diff komutunu (git yoksa değişen dosyaları ve satır aralıklarını) ve test komutunu ver; yapanın gerekçesini verme. İste: kodu değiştirme; diff'ten ve o riskten başla, başka kodu yalnızca bir şüpheyi doğrulamak için oku, projeyi gezme; test komutunu en fazla bir kez, ayrıca yalnızca küçük, hedefli denemeler çalıştır. Aranan: yarım düzeltme, kaçırılan girdi türü veya sınır, veri kaybı, düzeltmesiz kodda da geçecek test. Üslup değil, yalnızca gerçek hata; en fazla 5 bulgu, her biri tek satır: `dosya:satır · girdi veya sıra · beklenen · olan`; yoksa `bulgu yok`. Bulguları testle veya koddan doğrula.

Kullanıcının ayarı varsa `~/.vites/ayar.md`dedir; alt agent açmadan veya plan yazmadan önce dosya aracıyla değil komutla oku (`gc ~/.vites/ayar.md -Encoding utf8` veya `cat`); proje dışı okumada dosya aracı izne takılır. `kontrol` satırındaki model yukarıdakinin yerine geçer.

- `invoke_subagent`te `Model`i ayardaki veya tablodaki gibi, parantezdeki seviyeyle ver, yoksa açık olan model devralınır. `TypeName`: yazan veya komut çalıştıran işte `self`, yalnızca okumada `research`.
- Modelleri önceden listeleme, ayardaki veya tablodaki adı doğrudan kullan.
- Alt agent çalışırken durum sorma, mesaj atma, komut çalıştırma. Dökümünü açma, araç çağırmayı bırak; bitince sistem seni uyandırır, kaldığın adımdan sürdür.

Kodu düzeltme. Doğrulanan bulguları `devir.md`nin yalnızca `Kalan` bölümüne ekle, `karne.csv`ye satır ekleme. Kısaca yaz: kaç bulgu doğrulandı, dosya:satır, düzeltmek için `/vites-devam`.
