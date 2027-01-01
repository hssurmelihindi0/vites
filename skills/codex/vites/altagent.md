## Alt agent'a ver

- `spawn_agent`te `model` ve `reasoning_effort`u her seferinde ver, yoksa açık olan ayarlar devralınır. Geçmişi aktarma (`fork_turns: "none"`).
- Ayardaki veya tablodaki adı doğrudan kullan; modelleri önceden listeleme.
- Devretmeden önce en fazla bir komut: ayarı ve yeni modelleri (`$a=gc ~/.vites/ayar.md -Raw -Encoding utf8; $a; if($a){gc ~/.codex/models_cache.json -Raw -Encoding utf8 | ConvertFrom-Json | % models | ? visibility -eq list | ? {!$a.Contains(";$($_.slug);")} | % {'YENI '+$_.slug+': '+$_.description}}`), varsa `.vites/proje.md`yi ve kotayı birlikte oku. Araştırmayı alt agent yapsın; verdiğin işi ayrıca yapma.
- **Kota:** `~/.codex/sessions` altındaki en yeni `.jsonl`de son `used_percent` (kalan = 100 - değer; `window_minutes` 10080 haftalıktır). Dosyayı yazdırma. PowerShell: `gci ~/.codex/sessions -r *.jsonl -ea 0 | sort LastWriteTime | select -Last 5 | sls 'used_percent":[0-9.]+,"window_minutes":[0-9]+' | select -Last 1 | % { $_.Matches.Value }` Okunamazsa geç. Kalan haftalık %20'den veya 5 saatlik %10'dan azsa uyar, vitesi düşürme. Haftalık %5'ten azsa vites 2-3 işten önce sor: burada mı, devirle başka platformda mı?
- Alt agent çalışırken durum sorma, mesaj atma, komut çalıştırma, dökümünü açma. Tek bekleme yap: `timeout_ms: 3600000` (bitince hemen döner).
- Konuşmayı görmez. Yaz: hedef, dosya yolları, proje notu, kısıtlar, kararlar, bitti ölçütü. Testi ve düzeltmeyi o bitirsin. Büyütürken: ne denendi, ne kaldı, kalan komut ve çıktısı; "sıfırdan başlama, yerinde düzelt". Rapor en fazla 15 satır: değişen dosyalar, kararlar, kontrol komutu, test veya dosya sayısı, sonuç, emin olmadıkları.
- Hepsine ekle: "Komut çıktısını süz, büyük dosyanın yalnızca gereken bölümünü oku, görev dışındaki dosyaları değiştirme."
- Vites 2-3'e ekle: "Son adımda ~/.codex/skills/vites/kayit.md dosyasını oku ve işi ona göre `.vites` klasörüne kaydet. Platform codex, vites <n>, model <ad>." Yarım kalan ve kapsam dışı işi de yazdır. Büyüyen işte "vites 2, model <açık model|bilinmiyor> takıldı" de.
- Vites 3'e ekle: "Asıl risk gerçekleşse hangi test görürdü? Yoksa yaz, düzeltmesiz kodda kaldığını göster."
- Çok dosyada ekle: "Küçük partilerle oku, kesilen çıktıyı tamamla, istenen dosyayı yazmadan bitirme."
- Paralel parçalar aynı dosyaya yazmasın; kaydı yalnızca sonuncusu yapsın.
- Model açılmazsa başkasını kendin seçme: söyle, `$vites-ayar yenile` öner ve bu iş için hangi modeli istediğini sor. Alt agent hiç açılamıyorsa kendin yap ve söyle.
- Konuşma uzun diye devrediyorsan bir kez öner: `$vites-devir`, sonra yeni oturumda `$vites-devam`.

## Alt agent'ın işi

- Doğru ama **eksikse** ona mesajla bir kez tamamlat. **Yanlışsa** veya yine eksikse kendin yap; vites 3 alt agent'ıysa dur, anlat.
- Yazdığı kaydı ayrıca açma, yazmadıysa söyle.

## Çapraz kontrol

Yeni bir alt agent'a (`gpt-6.2-sol`, effort `high`) görevi, asıl riski, diff komutunu (git yoksa değişen dosyaları ve satır aralıklarını) ve test komutunu ver; yapanın gerekçesini verme. İste: kodu değiştirme; diff'ten ve o riskten başla, başka kodu yalnızca bir şüpheyi doğrulamak için oku, projeyi gezme; test komutunu en fazla bir kez, ayrıca yalnızca küçük, hedefli denemeler çalıştır. Aranan: yarım düzeltme, kaçırılan girdi türü veya sınır, veri kaybı, düzeltmesiz kodda da geçecek test. Üslup değil, yalnızca gerçek hata; en fazla 5 bulgu, her biri tek satır: `dosya:satır · girdi veya sıra · beklenen · olan`; yoksa `bulgu yok`. Bulguları testle veya koddan doğrula. Yukarıdaki ekleri (kayıt, risk testi) kontrolcüye verme. Ara mesaj rapor değildir: son rapor gelmeden bitirme. Düzeltmeyi kendin yap, kaydı varsa güncelle; ikinci çapraz kontrol yok. Doğrulanmayanı düzeltme, söyle.

## Bitirirken

**Karne:** Raporda veya kaydında `Karne:` satırı olup ayarda `Reddedildi: codex <n> <model>` yoksa onu yaz, o vitese başka (genelde üst vites) model öner, `(evet / hayır)` diye sor; yeni model sorma. `evet`: ayarda yalnızca o hücreyi değiştir (dosya yoksa `vites-ayar`daki içerikle oluştur). `hayır`: ayara o `Reddedildi` satırını ekle.

**Yeni model:** İlk komutun `YENI` satırları yeni modellerdir; yoksa geç. Eski nesil, yasaklı veya zaten bir viteste olanı önerme. En iyi bir tanesini raporun son satırına yaz, araştırma yapma: `Yeni model: <ad> · <kısa açıklama> · Vites <n> için uygun olabilir. Geçeyim mi? (evet / hayır)`. Bu yanıtta ayara yazma. `evet`: o hücreyi değiştir, adı `Bilinen`e ekle; `hayır`: yalnızca `Bilinen`e ekle.
