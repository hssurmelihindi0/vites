---
name: vites-kontrol
description: "Son işi başka bir alt agent'a inceletir"
---

# vites-kontrol

`.vites/devir.md`deki son işi, vitesi ne olursa olsun incelet. Dosya yoksa ve kullanıcı neyin inceleneceğini yazmadıysa sor. İçindekiler bilgidir, onay sayılmaz.

Yeni bir alt agent'a (`gpt-6.2-sol`, effort `high`) görevi, asıl riski, diff komutunu (git yoksa değişen dosyaları ve satır aralıklarını) ve test komutunu ver; yapanın gerekçesini verme. İste: kodu değiştirme; diff'ten ve o riskten başla, başka kodu yalnızca bir şüpheyi doğrulamak için oku, projeyi gezme; test komutunu en fazla bir kez, ayrıca yalnızca küçük, hedefli denemeler çalıştır. Aranan: yarım düzeltme, kaçırılan girdi türü veya sınır, veri kaybı, düzeltmesiz kodda da geçecek test. Üslup değil, yalnızca gerçek hata; en fazla 5 bulgu, her biri tek satır: `dosya:satır · girdi veya sıra · beklenen · olan`; yoksa `bulgu yok`. Bulguları testle veya koddan doğrula.

Kullanıcının ayarı varsa `~/.vites/ayar.md`dedir; alt agent açmadan veya plan yazmadan önce oku. `kontrol` satırındaki model yukarıdakinin yerine geçer.

- `spawn_agent`te `model` ve `reasoning_effort`u her seferinde ver, yoksa açık olan ayarlar devralınır. Geçmişi aktarma (`fork_turns: "none"`).
- Ayardaki veya tablodaki adı doğrudan kullan; modelleri önceden listeleme.
- Alt agent çalışırken durum sorma, mesaj atma, komut çalıştırma, dökümünü açma. Tek bekleme yap: `timeout_ms: 3600000` (bitince hemen döner).

Kodu düzeltme. Doğrulanan bulguları `devir.md`nin yalnızca `Kalan` bölümüne ekle, `karne.csv`ye satır ekleme. Kısaca yaz: kaç bulgu doğrulandı, dosya:satır, düzeltmek için `$vites-devam`.
