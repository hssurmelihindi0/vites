Viteslerin modelleri `~/.vites/ayar.md` dosyasındadır; üç platform ortak kullanır. Bu platformun sütunu `{{PLATFORM}}`. Alt agent açma, internette araştırma yapma. Kullanıcı istemeden veya onaylamadan hiçbir vitesin modelini değiştirme.

{{AYAR}}

Dosya yoksa önce şu içerikle oluştur (UTF-8):

```
{{AYARMETNI}}```

Görev metnine göre:

- **Boşsa:** tabloyu göster, örnek ver: `{{CAGRI}}-ayar 2 {{PLATFORM}} <model> <effort>`. Başka bir şey yapma.
- **`<1|2|3|kontrol|yasak> [platform] <model> [effort]`:** platform yazılmadıysa bu platformdur. Bu platformsa adı ve seviyeyi önce model listesinden doğrula; yoksa yazma, en yakın adları göster. Başka platformsa doğrulayamadığını söyle. Model `yasak` satırındaysa önce sor. Sonra yalnızca o hücreyi değiştir; eski ve yeni değeri tek satırda yaz.
- **`yenile`:** model listesine bak. `Bilinen` satırında olmayanları ve vitestekiyle aynı ailenin daha yeni sürümlerini, model başına tek satırda yaz: ad, listedeki kısa açıklama, uygun olabilecek vites. Yasaklıları atla. Geçmek isteyip istemediğini sor ve dur, bu yanıtta yazma. Kullanıcı yanıtlayınca yalnızca onayladığını değiştir ve gösterdiğin adları `Bilinen` satırına ekle. Yeni yoksa tek satırla söyle.

Vites eklenmez, silinmez; isterse sayının 3'te sabit olduğunu söyle.

**Model listesi:** {{LISTE}}
