---
name: vites-kayit
description: "vites alt agent'ının kayıt kuralları"
user-invocable: false
---

Yalnızca bu işte olanı yaz, bilinmeyene "bilinmiyor" de. Şifre, anahtar, kişisel veri yazma. Hepsi UTF-8.

- `.vites/devir.md`, en fazla 50 satır, `##` başlıkları: `Görev`, `Yapılanlar`, `Değişen dosyalar`, `Kararlar` (neden, tarih), `Kontrol` (komut, test sayısı, gerçek sonuç), `Kalan`, `Açık sorular` (kim cevaplayacak), `Tuzaklar`, `Güncelleme` (tarih, platform).
- Dosya varsa oku, baştan yazma, ilgili satırları düzenle. Eski `Kararlar`, `Tuzaklar`, cevapsız `Açık sorular`, bitmemiş `Kalan` (başına "Önceki iş:") kelimesi kelimesine kalır; bu işte biten `Kalan` maddesi çıkar; artık geçerli olmayan karar veya tuzağın sonuna "(geçersiz)" yazılır; gerisi yenilenir. Sığmazsa önce geçersizleri sil.
- `.vites/karne.csv` sonuna bu iş için tek satır, eskilere dokunma; dosya yoksa başlık: `tarih;platform;vites;model;is;sonuc;buyudu;capraz`. `is` en fazla 8 kelime, `sonuc` `gecti|kaldi|kontrolsuz`, `buyudu` (alt vitesten geldiyse) `evet|hayir`, `capraz` doğrulanmış hata sayısı veya yapılmadıysa `-`. Çapraz kontrol sonrası düzeltmede yeni satır ekleme, işin satırında `capraz`ı güncelle.
- `.vites/.gitignore` yoksa içine `devir.md` ve `karne.csv` yaz.
