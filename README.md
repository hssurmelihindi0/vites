![vites: her işi, zorluğuna uygun modele yaptırır](gorsel/kapak.png)

# vites

**Türkçe** | [English](README.en.md)

Her işe en güçlü modeli harcama. Oturumu orta güçteki **vites 2** modeliyle açarsın; işi, zor olanı da, önce o dener. **vites** yalnızca takıldığında güçlü modeli devreye sokar.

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
    A["/vites görev"] --> B[Açık model kendisi yapar]
    B --> C{Test geçti mi?}
    C -->|hayır| D[Bir kez kendisi düzeltir]
    D --> F{Hâlâ kalıyor mu?}
    F -->|evet: takıldı| E[Vites 3 modeli]
    F -->|hayır| C
    C -->|evet| G[Bitti]
    E -->|o da çözemedi| H[Durur, anlatır]
```

Takılmak şudur: düzeltmeden sonra test veya kontrol hâlâ kalıyor, ya da nedeni bulunamıyor veya riskin giderildiğini gösteren bir test yazılıp çalıştırılamıyor. Güçlü model sıfırdan başlamaz; ne denendiğini ve kalan komutu alır, işi yerinde düzeltir.

Vites 3 işlerinde (para, güvenlik, veri kaybı riski gibi) asıl riski gören bir test istenir; iş bitince de çapraz kontrol isteyip istemediğin sorulur. Alt agent'a iş şu durumlarda da gider: `/vites-3` yazarsan, büyük bağımsız parçalar aynı anda yürüyecekse veya konuşma çok uzadıysa.

## Oturumu vites 2 modeliyle aç

vites oturumun modelini değiştiremez; bunu sen seçersin.

| Platform | Nasıl |
|---|---|
| Claude Code | `/model sonnet` yaz (veya `claude --model sonnet`) |
| Codex | `codex -m gpt-6.2-sol` ile başlat veya `/model` ile seç |
| Antigravity | Model menüsünden `Gemini Neon (Medium)` seç |

Güçlü modeli baştan istiyorsan `/vites-3` yaz.

## Vitesler

| Vites | İş | Claude Code | Codex | Antigravity |
|---|---|---|---|---|
| 0 | Kısa soru, tek yerde düzeltme | açık olan model | açık olan model | açık olan model |
| 1 | Tarama, listeleme, kısa özet, kayıt | Haiku | gpt-6-luna, low | Gemini Helium (Medium) |
| 2 | Tarifi belli kod, test, belge | Sonnet, medium | gpt-6.2-sol, medium | Gemini Neon (Medium) |
| 3 | Mimari, nedeni bilinmeyen hata, para, güvenlik | Opus, high | gpt-6.3-astra, high | Gemini Neon (High) |

Bunlar başlangıç modelleridir; [değiştirebilirsin](#modelleri-değiştirmek). Tablodaki vites 1 ve 2 modelleri yalnızca alt agent açılırken kullanılır; vites 3 modeli de yalnızca takılınca veya `/vites-3` ile açılır. Riskte kararsız kalırsa işi vites 3 sayar. Kod veya veri değiştiren vites 3 işinin testi geçince vites, yeni bir alt agent'a kontrol ettirmeyi önerir; ek kullanım harcadığı için yalnızca `evet` dersen yapar. Kontrolcü yalnızca değişikliğe ve asıl riske bakar.

## Kurulum

Claude Code'da eklenti olarak, Git ve Python gerekmeden:

```text
/plugin marketplace add hssurmelihindi0/vites
/plugin install vites@vites
```

Sonra yeni bir oturum aç ve `/vites-ayar` yaz. Uzun adlar (`/vites:vites`) da çalışır. İngilizcesi `vites-en@vites`; ikisinden yalnızca birini kur, komut adları çakışır. Aşağıdaki yolla daha önce kurduysan ikisini birden tutma.

Codex ve Antigravity için (Claude Code'da da olur), Git ve Python 3 varsa:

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
| `/vites-3 <görev>` | İşi doğrudan güçlü modele yaptırır |
| `/vites-plan <görev>` | Yalnızca planı gösterir |
| `/vites-proje` | Proje notu çıkarır: test komutları, riskli yollar |
| `/vites-devir` | Konuşmadaki işi `devir.md`ye yazar |
| `/vites-devam` | `devir.md`de kalan işi sürdürür |
| `/vites-kontrol` | Son işi başka bir alt agent'a inceletir |
| `/vites-ayar` | Viteslerdeki modelleri gösterir, değiştirir |
| `/vites-karne` | Hangi modelin ne kadar başarılı olduğunu özetler, takıldığı iş türünü söyler ve model önerir |

Codex'te `/` yerine `$` yazılır: `$vites`, `$vites-plan`.

Komut mesajın başında, ortasında veya sonunda olabilir. Boşluklu yazım (`/vites devam`) da çalışır; tireli yazım yalnızca gereken kuralları yüklediği için daha az harcar.

## Modelleri değiştirmek

Viteslerin modelleri `~/.vites/ayar.md` dosyasındadır. Üç platform aynı dosyayı kullanır, vites'i güncellemek onu silmez. Dosya yoksa yukarıdaki tablo geçerlidir; `/vites-ayar` ilk kullanımda oluşturur.

| Yazım | Ne yapar |
|---|---|
| `/vites-ayar` | Hangi viteste hangi model olduğunu gösterir |
| `/vites-ayar 2 codex gpt-6.2-sol high` | Vites 2'nin Codex modelini değiştirir |
| `/vites-ayar yenile` | Yeni modelleri arar, geçmek isteyip istemediğini sorar |

Yeni bir model çıkarsa vites, alt agent açtığı bir işin sonunda tek satırla önerir. Sen "evet" demeden hiçbir vitesin modeli değişmez; "hayır" dersen o model bir daha önerilmez. Vites sayısı 3'te sabittir.

Claude Code alt agent'larda yalnızca `haiku`, `sonnet`, `opus` gibi aile adlarını kabul eder. Ailenin hangi sürümünün açılacağına Claude Code karar verir.

## Platformlar arasında devam etmek

Notlar projenin kökündeki `.vites` klasöründe durur ve üç platformda da ortaktır. Bir platformda hakkın biterse `/vites-devir` yaz, diğerinde `/vites-devam` ile sürdür.

| Dosya | İçinde ne var |
|---|---|
| `proje.md` | Proje notu; elle düzeltebilirsin |
| `devir.md` | Yapılanlar, kararlar, kalan iş |
| `karne.csv` | Vites, model ve sonuç kaydı |

`devir.md` ve `karne.csv` git'e girmez.

Açık modelin sorunsuz bitirdiği iş karneye yazılmaz. Bu yüzden sayılar, özellikle vites 2'de, başarı oranı değildir.

Karne sorunları kendisi de fark eder: aynı vites ve modelin son 10 (veya daha az) kaydından 3'ü veya fazlası kaldıysa iş sonunda başka bir model önerip `evet / hayır` diye sorar. `evet` demeden hiçbir şey değişmez; `hayır` dersen aynı öneriyi tekrarlamaz.

## Bilmen gerekenler

- **Testin göstermediği hata kaçabilir.** Orta model takılmadıkça güçlü model devreye girmez. Yanlış ama testi geçen bir sonucu yalnızca çapraz kontrol yakalayabilir, o da her zaman değil. Para, güvenlik veya veri kaybı riski olan işte sorulunca `evet` demek bu yüzden mantıklı.
- **Tek başına orta model daha ucuzdur.** vites'in kontrolleri de token harcar; [ölçüm](#ölçüm) aşağıda.
- **Takılınca güçlü modele geçiş garanti değil.** Claude Code'da küçük bir kanca (hook), iş takılmış halde bitmek üzereyken oturumu bir kez durdurur. Canlı bir denemede hafif bir model bunun üzerine işi güçlü modele verdi, başka bir denemede gerekçe söyleyip vermedi. Codex ve Antigravity'de kanca yok; orada eski sonuç geçerli (çok hafif bir modelle 8 denemede 0), takıldığını görürsen `$vites-3` / `/vites-3` yaz.
- **Kanca, bilgisayarında çalışan yerel bir betiktir** (`dur.sh`). O oturumun kendi dökümünü ve vites ayarını okur, hiçbir yere bir şey göndermez, dosya yazmaz. Dosya değiştirip hiç komut çalıştırmadan "Bitti" denirse de bir kez durdurur. Windows'ta Git Bash gerekir.
- **Uzun konuşma pahalıdır.** Ana oturum her adımda bütün konuşmayı yeniden okur; vites'i yeni oturumda kullanmak daha az harcar.
- **Vites 3 yavaştır.** Denemelerde tek bir iş yaklaşık 2 ile 10 dakika arasında sürdü.
- **Antigravity'de otomatik çağrılma tamamen kapatılamıyor.** Skill, mesajda `/vites` yoksa kendini uygulamamasını söyler.
- **Model adları eskir.** Başlangıç modelleri Aralık 2026'ya aittir ve hesabında açık olmayabilir. Bir model açılmazsa vites yerine başkasını kendisi seçmez, sana sorar.

## Ölçüm

Codex'te 6 küçük kodlama görevi, 9 deneme. Maliyet, her görevden bir denemenin liste fiyatıyla toplamıdır.

| Yol | Maliyet | Gizli testi geçen |
|---|---|---|
| Yalnız orta model (gpt-6.2-sol medium) | 0,49 $ | 7/9 |
| Orta model + vites | 0,98 $ | 7/9 |
| Yalnız güçlü model (gpt-6.3-astra high) | 2,24 $ | 7/9 |

En büyük tasarruf oturumu orta modelle açmaktan geliyor. Tablolardaki vites satırları, çapraz kontrolün riskli işte kendiliğinden yapıldığı önceki kurala ait. Ek maliyet çoğunlukla ondandı: testlerin görmediği birkaç hata buldu, ama geçen deneme sayısını değiştirmedi. Örnek küçük, görevler yapay; Antigravity'de bu çalışma biçimi ölçülmedi.

Claude Code'da aynı küçük görevlerden 4'ü, birer deneme.

| Yol | Maliyet | Gizli testi geçen |
|---|---|---|
| Yalnız Sonnet (medium) | 0,68 $ | 3/4 |
| Sonnet (medium) + vites | 1,15 $ | 3/4 |
| Yalnız Opus (high) | 2,43 $ | 3/4 |

Üçü de aynı veri taşıma görevinde kaldı ve işi tamam bildirdi. vites'li oturum o işi riskli saymadığı için çapraz kontrol yaptırmadı; aynı durumda şimdi de sormaz.

Artık çapraz kontrol önce soruluyor. Aynı para görevinde `evet` denmeden maliyet (son sütun ikişer deneme; Claude Code'un öbür sütunları birer deneme; hepsi geçti):

| Platform | Yalnız orta model | vites, kendiliğinden kontrol | vites, önce sorar |
|---|---|---|---|
| Claude Code | 0,12 $ | 0,49 $ | 0,18 $ |
| Codex | 0,08 $ | 0,18 $ | 0,08 $ |

## Skill'i geliştirmek

`skills/` ve `skills-en/` altındaki dosyaları elle düzenleme; üretilirler.

- Kurallar: [kaynak/](kaynak/)
- Başlangıç modelleri: [uret.py](uret.py) içindeki `PLATFORMLAR`
- Komutlar: aynı dosyadaki `KOMUTLAR`
- İngilizce sürüm: [kaynak/en/](kaynak/en/) ve [ingilizce.py](ingilizce.py); bir kuralı değiştirince ikisini de güncelle

Sonra `python uret.py` çalıştır. İkisi de yenilenir, paylaşım zip'leri `dist/` altına yazılır. Kancayı (`kaynak/dur.sh`) değiştirdiysen `python test_dur.py` de çalıştır.

## Simge

| Platform | Ne görünür |
|---|---|
| Codex | Skill'in kendi logosu |
| Antigravity | vites eklentisinin logosu; Antigravity skill'e ayrı simge vermeye izin vermiyor |
| Claude Code | Menüdeki açıklamanın başında 🕹️; Claude Code skill'lerde görsel simge desteklemiyor |

Plan satırları üç platformda da 🕹️ ile başlar. Logoyu değiştirmek için [gorsel/logo.svg](gorsel/logo.svg) dosyasını değiştirip `python uret.py` çalıştır.

## Lisans

[MIT](LICENSE)
