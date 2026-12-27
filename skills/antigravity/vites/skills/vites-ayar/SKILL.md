---
name: vites-ayar
description: "Yalnızca /vites-ayar yazılırsa: Viteslerdeki modelleri gösterir, değiştirir"
---

# vites-ayar

Viteslerin modelleri `~/.vites/ayar.md` dosyasındadır; üç platform ortak kullanır. Bu platformun sütunu `antigravity`. Alt agent açma, internette araştırma yapma. Kullanıcı istemeden veya onaylamadan hiçbir vitesin modelini değiştirme.

Kullanıcının ayarı varsa `~/.vites/ayar.md`dedir; alt agent açmadan veya plan yazmadan önce dosya aracıyla değil komutla oku (`gc ~/.vites/ayar.md -Encoding utf8` veya `cat`); proje dışı okumada dosya aracı izne takılır.

Dosya yoksa önce şu içerikle oluştur (UTF-8):

```
# vites ayarı

Değiştirmek için: /vites-ayar (Codex'te $vites-ayar) veya elle.

| Vites | claude | codex | antigravity |
|---|---|---|---|
| 1 | haiku | gpt-6-luna low | Gemini Helium (Medium) |
| 2 | sonnet medium | gpt-6.2-sol medium | Gemini Neon (Medium) |
| 3 | opus high | gpt-6.3-astra high | Gemini Neon (High) |
| kontrol | sonnet high | gpt-6.2-sol high | Gemini Neon (High) |
| yasak | fable | - | Gemini Carbon, Orchestrator |

Bilinen modeller yeniden önerilmez.

- Bilinen: claude ;haiku;sonnet;opus;fable;
- Bilinen: codex ;gpt-6.3-astra;gpt-6.2-astra;gpt-6-astra;gpt-6.2-sol;gpt-6.1-sol;gpt-6-sol;gpt-6.1-terra;gpt-6-luna;gpt-5.6-luna;
- Bilinen: antigravity ;Gemini Neon;Gemini Helium;Gemini Hydrogen;Gemini Carbon;Orchestrator;
```

Görev metnine göre:

- **Boşsa:** tabloyu göster, örnek ver: `/vites-ayar 2 antigravity <model> <effort>`. Başka bir şey yapma.
- **`<1|2|3|kontrol|yasak> [platform] <model> [effort]`:** platform yazılmadıysa bu platformdur. Bu platformsa adı ve seviyeyi önce model listesinden doğrula; yoksa yazma, en yakın adları göster. Başka platformsa doğrulayamadığını söyle. Model `yasak` satırındaysa önce sor. Sonra yalnızca o hücreyi değiştir; eski ve yeni değeri tek satırda yaz.
- **`yenile`:** model listesine bak. `Bilinen` satırında olmayanları ve vitestekiyle aynı ailenin daha yeni sürümlerini, model başına tek satırda yaz: ad, listedeki kısa açıklama, uygun olabilecek vites. Yasaklıları atla. Geçmek isteyip istemediğini sor ve dur, bu yanıtta yazma. Kullanıcı yanıtlayınca yalnızca onayladığını değiştir ve gösterdiğin adları `Bilinen` satırına ekle. Yeni yoksa tek satırla söyle.

Vites eklenmez, silinmez; isterse sayının 3'te sabit olduğunu söyle.

**Model listesi:** `invoke_subagent` aracının `Model` alanında yazan seçenekler (açıklamaları yoktur); komut çalıştırma, `agy models` sandbox'ta çalışmaz.
