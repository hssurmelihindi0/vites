![vites: her işi, zorluğuna uygun modele yaptırır](gorsel/kapak.png)

# vites

**Türkçe** | [English](README.en.md)

Her işe en güçlü modeli harcama. **vites**, verdiğin görevin zorluğunu tartar, gerekirse böler ve her parçayı uygun modele yaptırır: basit iş ucuz modele, zor ve riskli iş güçlü modele gider.

Claude Code, Codex ve Antigravity'de çalışır. Yalnızca sen çağırınca devreye girer.

[Kurulum](#kurulum) · [Komutlar](#komutlar) · [Modelleri değiştirmek](#modelleri-değiştirmek) · [Bilmen gerekenler](#bilmen-gerekenler)

> **English:** Hands each task to a model that fits its difficulty, in Claude Code, Codex and Antigravity. [Read in English](README.en.md)

## Nasıl çalışır

Görevi yaz:

```text
/vites banka.py transferde yanlış bakiye bırakıyor, düzelt
```

vites önce planını tek satırla söyler, sonra onay beklemeden başlar. Örneğin:

```text
🕹️ Vites 3 · Opus, high · transfer hatası · para işi
```

```mermaid
flowchart TD
    A["/vites görev"] --> B{Ne kadar zor?}
    B -->|tarama, özet| C[Vites 1]
    B -->|tarifi belli iş| D[Vites 2]
    B -->|zor veya riskli| E[Vites 3]
    C --> F{Doğru mu?}
    D --> F
    E --> F
    F -->|evet| G[Bitti]
    F -->|yanlış| H[Bir üst vites]
    H --> F
```

Vites 3 de çözemezse durur ve bulduklarını anlatır. Kısa soruları alt agent açmadan, açık olan modelle kendisi yapar (vites 0).

## Vitesler

| Vites | İş | Claude Code | Codex | Antigravity |
|---|---|---|---|---|
| 0 | Kısa soru, tek yerde düzeltme | açık olan model | açık olan model | açık olan model |
| 1 | Tarama, listeleme, kısa özet, kayıt | Haiku | gpt-6-luna, low | Gemini Helium (Medium) |
| 2 | Tarifi belli kod, test, belge | Sonnet, medium | gpt-6.2-sol, medium | Gemini Neon (Medium) |
| 3 | Mimari, nedeni bilinmeyen hata, para, güvenlik | Opus, high | gpt-6.3-astra, high | Gemini Neon (High) |

Bunlar başlangıç modelleridir; [değiştirebilirsin](#modelleri-değiştirmek). Kararsız kalırsa üst vitesi seçer. Sonuç yanlış çıkarsa işi bir üst vitese verir. Kod veya veri değiştiren vites 3 işleri, testi geçtikten sonra yeni bir alt agent'a bir kez daha kontrol ettirir.

## Kurulum

Git ve Python 3 varsa:

```bash
git clone https://github.com/hssurmelihindi0/vites.git
cd vites
python uret.py --kur claude
```

`claude` yerine `codex` veya `antigravity` yazabilirsin; hiçbirini yazmazsan üçüne de kurar. Sonra yeni bir oturum aç ve `/vites-ayar` yaz (Codex'te `$vites-ayar`): vites tablosunu görüyorsan kurulmuştur.

Güncellemek için klasörde `git pull` yapıp aynı komutu yeniden çalıştır. Model ayarların silinmez.

<details>
<summary>Python olmadan, elle kurmak</summary>

Sayfanın üstündeki **Code > Download ZIP** ile indir, aç ve kullandığın platformun klasörünü kopyala:

| Platform | Kopyalanacak klasör | Hedef |
|---|---|---|
| Claude Code | `skills/claude` içindeki bütün klasörler | `~/.claude/skills/` |
| Codex | `skills/codex` içindeki bütün klasörler | `~/.codex/skills/` |
| Antigravity | `skills/antigravity/vites` | `~/.gemini/config/plugins/` |

Eski sürümü elle kurduysan önce `~/.agents/skills/vites` ve `~/.gemini/config/skills/vites` klasörlerini sil; `uret.py --kur` bunu kendisi yapar. Codex sürümünü `~/.agents/skills` altına kurma: Antigravity orayı da okur, komutları iki kez görür ve yanlış model adlarını kullanabilir.

</details>

İngilizce sürüm için `--kur` yerine `--install` yaz. İki sürüm birbirinin yerine geçer; notları ve ayarları ayrıdır.

## Komutlar

| Yazım | Ne yapar |
|---|---|
| `/vites <görev>` | Vitesi kendisi seçer |
| `/vites-1`, `/vites-2`, `/vites-3 <görev>` | Vitesi sen seçersin |
| `/vites-plan <görev>` | Yalnızca planı gösterir |
| `/vites-proje` | Proje notu çıkarır: test komutları, riskli yollar |
| `/vites-devir` | Konuşmadaki işi `devir.md`ye yazar |
| `/vites-devam` | `devir.md`de kalan işi sürdürür |
| `/vites-kontrol` | Son işi başka bir alt agent'a inceletir |
| `/vites-ayar` | Viteslerdeki modelleri gösterir, değiştirir |
| `/vites-karne` | Hangi modelin ne kadar başarılı olduğunu özetler |

Codex'te `/` yerine `$` yazılır: `$vites`, `$vites-plan`.

Komut mesajın başında, ortasında veya sonunda olabilir. Boşluklu yazım (`/vites devam`) da çalışır; tireli yazım yalnızca gereken kuralları yüklediği için daha az harcar.

## Modelleri değiştirmek

Viteslerin modelleri `~/.vites/ayar.md` dosyasındadır. Üç platform aynı dosyayı kullanır, vites'i güncellemek onu silmez. Dosya yoksa yukarıdaki tablo geçerlidir; `/vites-ayar` ilk kullanımda oluşturur.

| Yazım | Ne yapar |
|---|---|
| `/vites-ayar` | Hangi viteste hangi model olduğunu gösterir |
| `/vites-ayar 2 codex gpt-6.2-sol high` | Vites 2'nin Codex modelini değiştirir |
| `/vites-ayar yenile` | Yeni modelleri arar, geçmek isteyip istemediğini sorar |

Yeni bir model çıkarsa vites, işin sonunda tek satırla önerir. Sen "evet" demeden hiçbir vitesin modeli değişmez; "hayır" dersen o model bir daha önerilmez. Vites sayısı 3'te sabittir.

Claude Code alt agent'larda yalnızca `haiku`, `sonnet`, `opus` gibi aile adlarını kabul eder. Ailenin hangi sürümünün açılacağına Claude Code karar verir.

## Platformlar arasında devam etmek

Notlar projenin kökündeki `.vites` klasöründe durur ve üç platformda da ortaktır. Bir platformda hakkın biterse `/vites-devir` yaz, diğerinde `/vites-devam` ile sürdür.

| Dosya | İçinde ne var |
|---|---|
| `proje.md` | Proje notu; elle düzeltebilirsin |
| `devir.md` | Yapılanlar, kararlar, kalan iş |
| `karne.csv` | Vites, model ve sonuç kaydı |

`devir.md` ve `karne.csv` git'e girmez.

## Bilmen gerekenler

- **Tasarruf oranı ölçülmedi.** Kayıt ve çapraz kontrol de token harcar. Çok küçük işte vites kullanmak daha pahalıya gelebilir.
- **Uzun konuşma pahalıdır.** Ana oturum her adımda bütün konuşmayı yeniden okur; vites'i yeni oturumda kullanmak daha az harcar.
- **Vites 3 yavaştır.** Denemelerde tek bir iş yaklaşık 2 ile 10 dakika arasında sürdü.
- **Antigravity'de otomatik çağrılma tamamen kapatılamıyor.** Skill, mesajda `/vites` yoksa kendini uygulamamasını söyler.
- **Model adları eskir.** Başlangıç modelleri Aralık 2026'ya aittir ve hesabında açık olmayabilir. Bir model açılmazsa vites yerine başkasını kendisi seçmez, sana sorar.

## Skill'i geliştirmek

`skills/` ve `skills-en/` altındaki dosyaları elle düzenleme; üretilirler.

- Kurallar: [kaynak/](kaynak/)
- Başlangıç modelleri: [uret.py](uret.py) içindeki `PLATFORMLAR`
- Komutlar: aynı dosyadaki `KOMUTLAR`
- İngilizce sürüm: [kaynak/en/](kaynak/en/) ve [ingilizce.py](ingilizce.py); bir kuralı değiştirince ikisini de güncelle

Sonra `python uret.py` çalıştır. İkisi de yenilenir, paylaşım zip'leri `dist/` altına yazılır.

## Simge

| Platform | Ne görünür |
|---|---|
| Codex | Skill'in kendi logosu |
| Antigravity | vites eklentisinin logosu; Antigravity skill'e ayrı simge vermeye izin vermiyor |
| Claude Code | Menüdeki açıklamanın başında 🕹️; Claude Code skill'lerde görsel simge desteklemiyor |

Plan satırları üç platformda da 🕹️ ile başlar. Logoyu değiştirmek için [gorsel/logo.svg](gorsel/logo.svg) dosyasını değiştirip `python uret.py` çalıştır.

## Lisans

[MIT](LICENSE)
