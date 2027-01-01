## Alt agent'a ver

{{DEVRET}}
- Devretmeden önce en fazla bir komut: {{ILKKOMUT}}varsa `.vites/proje.md`yi ve kotayı birlikte oku. Araştırmayı alt agent yapsın; verdiğin işi ayrıca yapma.
- **Kota:** {{KOTA}} Okunamazsa geç. Kalan haftalık %20'den veya 5 saatlik %10'dan azsa uyar, vitesi düşürme. Haftalık %5'ten azsa vites 2-3 işten önce sor: burada mı, devirle başka platformda mı?
- {{BEKLEME}}
- Konuşmayı görmez. Yaz: hedef, dosya yolları, proje notu, kısıtlar, kararlar, bitti ölçütü. Testi ve düzeltmeyi o bitirsin. Büyütürken: ne denendi, ne kaldı, kalan komut ve çıktısı; "sıfırdan başlama, yerinde düzelt". Rapor en fazla 15 satır: değişen dosyalar, kararlar, kontrol komutu, test veya dosya sayısı, sonuç, emin olmadıkları.
- Hepsine ekle: "Komut çıktısını süz, büyük dosyanın yalnızca gereken bölümünü oku, görev dışındaki dosyaları değiştirme."
- Vites 2-3'e ekle: "Son adımda {{KAYITOKU}} ve işi ona göre `.vites` klasörüne kaydet. Platform {{PLATFORM}}, vites <n>, model <ad>." Yarım kalan ve kapsam dışı işi de yazdır. Büyüyen işte "vites 2, model <açık model|bilinmiyor> takıldı" de.
- Vites 3'e ekle: "Asıl risk gerçekleşse hangi test görürdü? Yoksa yaz, düzeltmesiz kodda kaldığını göster."
- Çok dosyada ekle: "Küçük partilerle oku, kesilen çıktıyı tamamla, istenen dosyayı yazmadan bitirme."
- Paralel parçalar aynı dosyaya yazmasın; kaydı yalnızca sonuncusu yapsın.
- Model açılmazsa başkasını kendin seçme: söyle, `{{CAGRI}}-ayar yenile` öner ve bu iş için hangi modeli istediğini sor. Alt agent hiç açılamıyorsa kendin yap ve söyle.
- Konuşma uzun diye devrediyorsan bir kez öner: `{{CAGRI}}-devir`, sonra yeni oturumda `{{CAGRI}}-devam`.

## Alt agent'ın işi

- Doğru ama **eksikse** ona mesajla bir kez tamamlat. **Yanlışsa** veya yine eksikse kendin yap; vites 3 alt agent'ıysa dur, anlat.
- Yazdığı kaydı ayrıca açma, yazmadıysa söyle.

## Çapraz kontrol

{{CAPRAZ}} Yukarıdaki ekleri (kayıt, risk testi) kontrolcüye verme. Ara mesaj rapor değildir: son rapor gelmeden bitirme. Düzeltmeyi kendin yap, kaydı varsa güncelle; ikinci çapraz kontrol yok. Doğrulanmayanı düzeltme, söyle.

## Bitirirken

**Karne:** Raporda veya kaydında `Karne:` satırı olup ayarda `Reddedildi: {{PLATFORM}} <n> <model>` yoksa onu yaz, o vitese başka (genelde üst vites) model öner, `(evet / hayır)` diye sor; yeni model sorma. `evet`: ayarda yalnızca o hücreyi değiştir (dosya yoksa `vites-ayar`daki içerikle oluştur). `hayır`: ayara o `Reddedildi` satırını ekle.

**Yeni model:** {{YENI}} Eski nesil, yasaklı veya zaten bir viteste olanı önerme. En iyi bir tanesini raporun son satırına yaz, araştırma yapma: `Yeni model: <ad> · <kısa açıklama> · Vites <n> için uygun olabilir. Geçeyim mi? (evet / hayır)`. Bu yanıtta ayara yazma. `evet`: o hücreyi değiştir, adı `Bilinen`e ekle; `hayır`: yalnızca `Bilinen`e ekle.
