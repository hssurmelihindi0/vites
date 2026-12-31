---
name: vites-proje
description: "Yalnızca /vites-proje yazılırsa: Proje notunu çıkarır"
---

# vites-proje

`.vites/proje.md`yi vites 1 alt agent'a (Gemini Helium (Medium)) yazdır, en fazla 30 satır: proje nedir, ana klasörler, dosyalarda görülen test, derleme ve çalıştırma komutları, dokunulmayacaklar, hep vites 3 sayılacak yollar (ödeme, yetki, veri taşıma gibi). Dosya varsa kullanıcının yazdıklarını kelimesi kelimesine koru. Şifre ve anahtar yazma. Kendin araştırma.

Kullanıcının ayarı varsa `~/.vites/ayar.md`dedir; alt agent açmadan veya plan yazmadan önce dosya aracıyla değil komutla oku (`gc ~/.vites/ayar.md -Encoding utf8` veya `cat`); proje dışı okumada dosya aracı izne takılır. Vites 1 satırındaki model yukarıdakinin yerine geçer.

- `invoke_subagent`te `Model`i ayardaki veya tablodaki gibi, parantezdeki seviyeyle ver, yoksa açık olan model devralınır. `TypeName`: yazan veya komut çalıştıran işte `self`, yalnızca okumada `research`.
- Modelleri önceden listeleme, ayardaki veya tablodaki adı doğrudan kullan.
- Alt agent çalışırken durum sorma, mesaj atma, komut çalıştırma. Dökümünü açma, araç çağırmayı bırak; bitince sistem seni uyandırır, kaldığın adımdan sürdür.

Sonucu kullanıcıya göster; elle düzeltebileceğini söyle.
