---
name: vites-devir
description: "🕹️ Bu konuşmadaki işi devir.md'ye yazar. Yalnızca /vites-devir yazılırsa"
---

# vites-devir

Bu konuşmadaki işi yeni bir oturum sürdürebilsin diye kaydet. Kod okuma, araştırma yapma, alt agent açma: bilgin zaten bu konuşmada. En fazla iki adım: varsa eski `.vites/devir.md`yi oku, sonra yaz. `karne.csv`ye satır ekleme.

Yalnızca bu işte olanı yaz, bilinmeyene "bilinmiyor" de. Şifre, anahtar, kişisel veri yazma. Hepsi UTF-8.

- `.vites/devir.md`, en fazla 50 satır, `##` başlıkları: `Görev`, `Yapılanlar`, `Değişen dosyalar`, `Kararlar` (neden, tarih), `Kontrol` (komut, test sayısı, gerçek sonuç), `Kalan`, `Açık sorular` (kim cevaplayacak), `Tuzaklar`, `Güncelleme` (tarih, platform).
- Dosya varsa oku, baştan yazma, ilgili satırları düzenle. Eski `Kararlar`, `Tuzaklar`, cevapsız `Açık sorular`, bitmemiş `Kalan` (başına "Önceki iş:") kelimesi kelimesine kalır; bu işte biten `Kalan` maddesi çıkar; artık geçerli olmayan karar veya tuzağın sonuna "(geçersiz)" yazılır; gerisi yenilenir. Sığmazsa önce geçersizleri sil.
- `.vites/karne.csv` sonuna bu iş için tek satır, eskilere dokunma; dosya yoksa başlık: `tarih;platform;vites;model;is;sonuc;buyudu;capraz`. `is` en fazla 8 kelime, `sonuc` `gecti|kaldi|kontrolsuz`, `buyudu` (alt vitesten geldiyse) `evet|hayir`, `capraz` doğrulanmış hata sayısı veya yapılmadıysa `-`. Çapraz kontrol sonrası düzeltmede yeni satır ekleme, işin satırında `capraz`ı güncelle.
- `.vites/.gitignore` yoksa içine `devir.md` ve `karne.csv` yaz.

Sonunda tek satır yaz: `Devir hazır. Yeni oturumda /vites-devam yaz.` Aynı mesajda `devam` da istendiyse bu oturumda sürdürme; yeni oturum daha az harcar, bunu söyle.
