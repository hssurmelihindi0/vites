---
name: vites-proje
description: "Proje notunu çıkarır"
---

# vites-proje

`.vites/proje.md`yi vites 1 alt agent'a (gpt-6-luna, low) yazdır, en fazla 30 satır: proje nedir, ana klasörler, dosyalarda görülen test, derleme ve çalıştırma komutları, dokunulmayacaklar, hep vites 3 sayılacak yollar (ödeme, yetki, veri taşıma gibi). Dosya varsa kullanıcının yazdıklarını kelimesi kelimesine koru. Şifre ve anahtar yazma. Kendin araştırma.

Kullanıcının ayarı varsa `~/.vites/ayar.md`dedir; alt agent açmadan veya plan yazmadan önce oku. Vites 1 satırındaki model yukarıdakinin yerine geçer.

- `spawn_agent`te `model` ve `reasoning_effort`u her seferinde ver, yoksa açık olan ayarlar devralınır. Geçmişi aktarma (`fork_turns: "none"`).
- Ayardaki veya tablodaki adı doğrudan kullan; modelleri önceden listeleme.
- Alt agent çalışırken durum sorma, mesaj atma, komut çalıştırma, dökümünü açma. Tek bekleme yap: `timeout_ms: 3600000` (bitince hemen döner).

Sonucu kullanıcıya göster; elle düzeltebileceğini söyle.
