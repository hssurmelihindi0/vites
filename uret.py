"""Tek kaynaktan üç vites sürümünü üretir.
python uret.py                -> skills/ klasörü ve dist/ altında paylaşım zip'leri
python uret.py --kur          -> ayrıca üç platforma da kurar
python uret.py --kur claude   -> yalnızca yazılan platformlara kurar (claude, codex, antigravity)
Kural değişikliği: kaynak/. Varsayılan modeller: aşağıdaki PLATFORMLAR; kullanıcınınki ~/.vites/ayar.md."""
import json, re, sys, zipfile
from pathlib import Path

ISLER = [
    "Birkaç araç çağrılık, az okumalı iş, kısa soru, tek yerde düzeltme",
    "Muhakemesiz iş: tarama, listeleme, veri çıkarma, dosya başına kısa özet, kuralı belli toplu değişiklik, kayıt",
    "Tarifi belli iş: kod, test, belge, rapor, nedeni bilinen hata",
    "Mimari karar, nedeni bilinmeyen hata, güvenlik, para, veri kaybı riski, eşzamanlılık, geri alınması zor değişiklik",
]
SABIT = "Vites sabit: {}. Risk yükseğini istiyorsa plandan önce tek satır uyar, yine de bu vitesle yap; büyütmeden önce sor."
# ad -> (kaynak dosya, menü açıklaması, mod)
KOMUTLAR = {
    "vites": ("ana", None, "Vitesi sen seç. Görev yalnızca `devam`, `devir`, `kontrol`, `proje` veya `karne` ise ya da `ayar` ile başlıyorsa {{ALTKOMUT}}. `plan` ile başlıyorsa yalnızca planı yaz. `1`, `2`, `3` ile başlıyorsa vites odur: risk yükseğini istiyorsa uyar ama uy, büyütmeden önce sor (`3 dosyayı özetle` gibi işin parçasıysa vites değildir)."),
    "vites-1": ("ana", "Görevi vites 1 ile yaptırır: tarama, özet", SABIT.format(1)),
    "vites-2": ("ana", "Görevi vites 2 ile yaptırır: tarifi belli iş", SABIT.format(2)),
    "vites-3": ("ana", "Görevi vites 3 ile yaptırır: zor veya riskli iş", SABIT.format(3)),
    "vites-plan": ("ana", "Yalnızca planı ve vitesleri gösterir", "Yalnızca planı yaz. Hiçbir şeyi değiştirme, alt agent açma. Sonunda başlatmak için `{{CAGRI}} <görev>` yazılacağını söyle."),
    "vites-devam": ("ana", "devir.md'de kalan işi sürdürür", "Görev, `.vites/devir.md`deki `Kalan` bölümüdür; kullanıcı ek bir şey yazdıysa ona göre daralt. Not eskimiş olabilir: önce nottaki dosya, yapılan ve kalanları tek komutla bugünkü kodla karşılaştır, uyuşmayanı söyle, kodu esas al. Yapılmış maddeyi yeniden yapma. Biten maddeyi, işi kendin yapsan da, tek düzenlemeyle `Kalan`dan `Yapılanlar`a taşı. Dosya veya kalan yoksa söyle ve dur. Vitesi sen seç."),
    "vites-devir": ("devir", "Bu konuşmadaki işi devir.md'ye yazar", ""),
    "vites-kontrol": ("kontrol", "Son işi başka bir alt agent'a inceletir", ""),
    "vites-proje": ("proje", "Proje notunu çıkarır", ""),
    "vites-ayar": ("ayar", "Viteslerdeki modelleri gösterir, değiştirir", ""),
    "vites-karne": ("karne", "Modellerin başarı kaydını özetler", ""),
}
CAPRAZ = "Yeni bir alt agent'a ({}) görevi, değişen dosyaları, test komutunu ver; yapanın gerekçesini verme. İste: kodu değiştirmeden yalnızca gerçek hatalar (asıl hatayı yakalamayan test dahil, üslup hariç), her biri için dosya:satır, hatayı gösteren girdi veya sıra, beklenen ve olan. Bulguları testle veya koddan doğrula."
GOREV = "Görev, kullanıcının mesajında `{}` dışında kalan metindir; komut mesajın başında, ortasında veya sonunda olabilir."

PLATFORMLAR = {
    "claude": dict(
        zip="vites-claude.zip", kur="~/.claude/skills",
        sutun=["model", "effort"], modeller=[("haiku", "verme"), ("sonnet", "medium"), ("opus", "high")],
        CAGRI="/vites", PLATFORM="claude", KM="sonnet", KONTROLCU="`sonnet`, effort `high`",
        # Claude Code skill'lerde görsel simge desteklemez; menüde emoji görünür.
        # Komut mesajın sonuna yazılırsa Claude Code yüklemez; bu yüzden ana skill'in açıklaması modele açıktır.
        ACIKLAMA="🕹️ Kullanıcının mesajında /vites geçiyorsa (başta, ortada, sonda) bu skill'i, /vites-… geçiyorsa o addaki skill'i kullan; yoksa kullanma. Görevi zorluğuna uygun modele yaptırır.",
        YUKSEK_EFFORT="Oturum effort'u `xhigh` veya üstüyse `medium` öner.",
        BEKLEME="Alt agent çalışırken durum sorma, mesaj atma, komut çalıştırma. Bitince sistem haber verir.",
        BILINEN="haiku;sonnet;opus;fable", YASAKLI="fable",
        # @yol: Claude Code dosyayı skill yüklenirken içeri alır; Read ve cat proje dışında izin ister.
        AYAR="Kullanıcının ayarı, varsa burada:\n\n@~/.vites/ayar.md\n\n", ILKKOMUT="",
        LISTE="Agent aracının `model` alanında yazan seçenekler; komut çalıştırma. Sürüm seçilemez, Claude Code o ailenin kendi belirlediği sürümünü açar; sorulursa söyle.",
        YENI="Bitirirken Agent aracının tanımındaki `model` seçeneklerini ayarın `Bilinen: claude` satırıyla karşılaştır; orada olmayan ad yenidir. Araç çağırma. Ayar veya yeni yoksa geç.",
        KOTA="`get_usage` aracı varsa (masaüstü uygulaması) vites 2-3 işten önce bir kez kullan; yüklemesi de tek komut sınırına girmez.",
        YASAK="`fable`, `xhigh`, `max` kullanma.",
        DEVRET="- Agent aracında `model`i her seferinde yaz, yoksa açık olan model devralınır; bu yüzden `fork` da kullanma. `effort` alanı varsa tablodakini ver.",
    ),
    "codex": dict(
        zip="vites-codex.zip", kur="~/.codex/skills",
        sutun=["model", "effort"], modeller=[("gpt-6-luna", "low"), ("gpt-6.2-sol", "medium"), ("gpt-6.3-astra", "high")],
        CAGRI="$vites", PLATFORM="codex", KM="gpt-6.2-sol", KONTROLCU="`gpt-6.2-sol`, effort `high`",
        ACIKLAMA="Görevi zorluğuna uygun modele yaptırır. Yalnızca $vites ile çağrılınca çalışır.",
        YUKSEK_EFFORT="Oturum effort'u `xhigh` veya üstüyse `medium` öner.",
        BEKLEME="Alt agent çalışırken durum sorma, mesaj atma, komut çalıştırma. Tek uzun bekleme yap.",
        BILINEN="gpt-6.3-astra;gpt-6.2-astra;gpt-6-astra;gpt-6.2-sol;gpt-6.1-sol;gpt-6-sol;gpt-6.1-terra;gpt-6-luna;gpt-5.6-luna", YASAKLI="-",
        AYAR="Kullanıcının ayarı varsa `~/.vites/ayar.md`dedir; alt agent açmadan veya plan yazmadan önce oku.",
        ILKKOMUT="ayarı ve yeni modelleri (`$a=gc ~/.vites/ayar.md -Raw -Encoding utf8; $a; if($a){gc ~/.codex/models_cache.json -Raw -Encoding utf8 | ConvertFrom-Json | % models | ? visibility -eq list | ? {!$a.Contains(\";$($_.slug);\")} | % {'YENI '+$_.slug+': '+$_.description}}`), ",
        LISTE="`gc ~/.codex/models_cache.json -Raw -Encoding utf8 | ConvertFrom-Json | % models | ? visibility -eq list | % {$_.slug+': '+$_.description+' ['+($_.supported_reasoning_levels.effort -join ',')+']'}`. Dosyayı yazdırma.",
        YENI="İlk komutun `YENI` satırları yeni modellerdir; yoksa geç.",
        KOTA="`~/.codex/sessions` altındaki en yeni `.jsonl`de son `used_percent` (kalan = 100 - değer; `window_minutes` 10080 haftalıktır). Dosyayı yazdırma. PowerShell: `gci ~/.codex/sessions -r *.jsonl | sort LastWriteTime | select -Last 5 | sls 'used_percent\":[0-9.]+,\"window_minutes\":[0-9]+' | select -Last 1 | % { $_.Matches.Value }`",
        YASAK="`xhigh`, `max`, `ultra` effort verme.",
        DEVRET="""- `spawn_agent`te `model` ve `reasoning_effort`u her seferinde ver, yoksa açık olan ayarlar devralınır. Geçmişi aktarma (`fork_turns: "none"`).
- Ayardaki veya tablodaki adı doğrudan kullan; modelleri önceden listeleme.""",
    ),
    "antigravity": dict(
        zip="vites-antigravity.zip", kur="~/.gemini/config/plugins/vites/skills",
        sutun=["Model"], modeller=[("Gemini Helium (Medium)",), ("Gemini Neon (Medium)",), ("Gemini Neon (High)",)],
        CAGRI="/vites", PLATFORM="antigravity", KM="Gemini Neon (High)", KONTROLCU="`Gemini Neon (High)`, `TypeName` `self`",
        ACIKLAMA="Yalnızca kullanıcı /vites yazarsa kullan. Görevi zorluğuna uygun modele yaptırır.",
        YUKSEK_EFFORT="Oturumun düşünme seviyesi `XHigh` veya üstüyse `Medium` öner.",
        BEKLEME="Alt agent çalışırken durum sorma, mesaj atma, komut çalıştırma. Araç çağırmayı bırak; bitince sistem seni uyandırır, kaldığın adımdan sürdür.",
        BILINEN="Gemini Neon;Gemini Helium;Gemini Hydrogen;Gemini Carbon;Orchestrator", YASAKLI="Gemini Carbon, Orchestrator",
        AYAR="Kullanıcının ayarı varsa `~/.vites/ayar.md`dedir; alt agent açmadan veya plan yazmadan önce dosya aracıyla değil komutla oku (`gc ~/.vites/ayar.md -Encoding utf8` veya `cat`); proje dışı okumada dosya aracı izne takılır.",
        ILKKOMUT="ayarı, ",
        LISTE="`invoke_subagent` aracının `Model` alanında yazan seçenekler (açıklamaları yoktur); komut çalıştırma, `agy models` sandbox'ta çalışmaz.",
        YENI="Bitirirken `invoke_subagent` aracının tanımındaki `Model` seçeneklerini, seviyeleri atıp (`Gemini Neon (High)` → `Gemini Neon`) ayarın `Bilinen: antigravity` satırıyla karşılaştır; orada olmayan `Gemini …` adı yenidir. Araç çağırma. Ayar dosyası veya yeni yoksa geç. Açıklamasını bilmiyorsan `açıklaması yok` yaz.",
        KOTA="`agy usage --json` içinde `gemini-weekly` ve `gemini-5h` için `remaining_fraction` (0.2 = %20). Sandbox'ta çalışmaz.",
        YASAK="Carbon'u hiçbir viteste, yedek olarak veya büyütürken de kullanma; `XHigh` ve `Orchestrator` da verme.",
        DEVRET="""- `invoke_subagent`te `Model`i ayardaki veya tablodaki gibi, parantezdeki seviyeyle ver, yoksa açık olan model devralınır. `TypeName`: yazan veya komut çalıştıran işte `self`, yalnızca okumada `research`.
- Modelleri önceden listeleme, ayardaki veya tablodaki adı doğrudan kullan.""",
    ),
}
OPENAI_YAML = '''interface:
  display_name: "{}"
  short_description: "{}"
  icon_small: "./assets/logo.svg"
  icon_large: "./assets/logo.svg"
  brand_color: "#FFC20E"
policy:
  allow_implicit_invocation: false
'''

# Antigravity simgeyi skill'den değil, onu saran eklentiden okur.
ANTIGRAVITY_EKLENTI = {
    "$schema": "https://antigravity.google/schemas/v1/plugin.json",
    "name": "vites",
    "displayName": "vites",
    "version": "1.2.0",
    "description": "Görevi zorluğuna göre uygun modele yaptırır",
    "license": "MIT",
    "logo": "assets/logo.svg",
}

def tablo(p):
    satir = lambda h: "| " + " | ".join(h) + " |"
    out = [satir(["Vites", "Ne zaman"] + [f"`{s}`" for s in p["sutun"]]), "|" + "---|" * (2 + len(p["sutun"]))]
    for i, is_ in enumerate(ISLER):
        m = p["modeller"][i - 1] if i else ["-"] * len(p["sutun"])
        out.append(satir([str(i), is_] + [x if x in ("-", "verme") else f"`{x}`" for x in m]))
    return "\n".join(out)

def ayar_metni():
    """~/.vites/ayar.md dosyasının ilk hâli: varsayılan modeller ve bilinen model listesi."""
    ps = list(PLATFORMLAR.values())
    satir = lambda ad, h: f"| {ad} | " + " | ".join(h) + " |"
    out = ["# vites ayarı", "", "Değiştirmek için: /vites-ayar (Codex'te $vites-ayar) veya elle.", "",
           satir("Vites", [p["PLATFORM"] for p in ps]), "|---|" + "---|" * len(ps)]
    out += [satir(i + 1, [" ".join(x for x in p["modeller"][i] if x != "verme") for p in ps]) for i in range(3)]
    out += [satir("kontrol", [p["KONTROLCU"].split(", `Type")[0].replace("`", "").replace(", effort", "") for p in ps]),
            satir("yasak", [p["YASAKLI"] for p in ps]), "", "Bilinen modeller yeniden önerilmez.", ""]
    out += [f"- Bilinen: {p['PLATFORM']} ;{p['BILINEN']};" for p in ps]
    return "\n".join(out) + "\n"

def skill(ad, komut):
    """Bir komutun SKILL.md metni."""
    p = PLATFORMLAR[ad]
    kaynak, menu, mod = KOMUTLAR[komut]
    oku = lambda n: (Path(__file__).parent / "kaynak" / f"{n}.md").read_text(encoding="utf-8")
    cagri = p["CAGRI"][0] + komut
    d = {k: v for k, v in p.items() if k.isupper()}
    gorev = GOREV.format(cagri) + (" Başka metin yoksa sor ve dur." if kaynak == "ana" and komut != "vites-devam" else "")
    d.update(TABLO=tablo(p), M1=p["modeller"][0][0], M2=p["modeller"][1][0], M3=p["modeller"][2][0],
             M1TAM=", ".join(x for x in p["modeller"][0] if x != "verme"), ALTKOMUT="Skill aracıyla `vites-<ad>` skill'ini yükle ve uygula" if ad == "claude" else p["kur"] + "/vites-<ad>/SKILL.md dosyasını oku ve uygula",
             KAYITOKU="Skill aracıyla `vites-kayit` skill'ini yükle" if ad == "claude" else p["kur"] + "/vites/kayit.md dosyasını oku", KAYIT=oku("kayit"),
             GOREV=gorev, MOD=mod, AYARMETNI=ayar_metni(), CAPRAZ=CAPRAZ.format(p["KONTROLCU"]))
    govde = oku(kaynak)
    if komut == "vites-plan":
        govde = govde.split("<!-- plan burada biter -->")[0]
    govde = govde.replace("<!-- plan burada biter -->\n", "")
    for _ in range(2):  # MOD metninin içinde de yer tutucu var
        govde = re.sub(r"\{\{(\w+)\}\}", lambda m: d[m[1]], govde)
    assert "{{" not in govde, (ad, komut)
    aciklama = p["ACIKLAMA"] if menu is None else {
        "claude": f"🕹️ {menu}. Yalnızca {cagri} yazılırsa", "codex": menu, "antigravity": f"Yalnızca {cagri} yazılırsa: {menu}"}[ad]
    on = f"name: {komut}\ndescription: {json.dumps(aciklama, ensure_ascii=False)}\n"
    if (ad, komut) == ("claude", "vites-ayar"):
        on += "allowed-tools: Read(~/.vites/**), Edit(~/.vites/**)\n"
    return f"---\n{on}---\n\n# {komut}\n\n{govde}"

def uret(ad):
    """Kurulum köküne göre dosya yolu -> içerik."""
    kok = Path(__file__).parent
    logo = (kok / "gorsel" / "logo.svg").read_text(encoding="utf-8")
    dosyalar = {f"{k}/SKILL.md": skill(ad, k) for k in KOMUTLAR}
    kayit = (kok / "kaynak" / "kayit.md").read_text(encoding="utf-8")
    if ad == "claude":  # Claude Code proje dışındaki dosyayı okumaya izin sorar; skill olarak yüklenince sormaz
        dosyalar["vites-kayit/SKILL.md"] = f'---\nname: vites-kayit\ndescription: "vites alt agent\'ının kayıt kuralları"\nuser-invocable: false\n---\n\n{kayit}'
    else:
        dosyalar["vites/kayit.md"] = kayit
    if ad == "codex":
        for k, (_, menu, _) in KOMUTLAR.items():
            dosyalar[f"{k}/agents/openai.yaml"] = OPENAI_YAML.format(k, menu or "Görevi zorluğuna göre uygun modele yaptırır")
            dosyalar[f"{k}/assets/logo.svg"] = logo
    if ad == "antigravity":  # logonun çevresinde %10 saydam boşluk ister
        dosyalar = {"vites/skills/" + y: s for y, s in dosyalar.items()}
        dosyalar["vites/plugin.json"] = json.dumps(ANTIGRAVITY_EKLENTI, ensure_ascii=False, indent=2) + "\n"
        dosyalar["vites/assets/logo.svg"] = logo.replace('viewBox="0 0 512 512"', 'viewBox="-64 -64 640 640"')
    return dosyalar

def main():
    kok = Path(__file__).parent
    arg = sys.argv[1:]
    if arg and arg[0] != "--kur" or set(arg[1:]) - set(PLATFORMLAR):
        sys.exit("Kullanım: python uret.py [--kur [claude] [codex] [antigravity]]")
    kurulacak = (arg[1:] or PLATFORMLAR) if arg else []
    (kok / "dist").mkdir(exist_ok=True)
    ayar = Path("~/.vites/ayar.md").expanduser()
    if kurulacak and not ayar.exists():  # var olan ayar kullanıcınındır, dokunma
        ayar.parent.mkdir(exist_ok=True)
        ayar.write_text(ayar_metni(), encoding="utf-8", newline="\n")
    for ad, p in PLATFORMLAR.items():
        dosyalar = uret(ad)
        hedefler = [kok / "skills" / ad] + ([Path(p["kur"].removesuffix("/vites/skills")).expanduser()] if ad in kurulacak else [])
        for h in hedefler:
            for yol, s in dosyalar.items():
                (h / yol).parent.mkdir(parents=True, exist_ok=True)
                (h / yol).write_text(s, encoding="utf-8", newline="\n")
        with zipfile.ZipFile(kok / "dist" / p["zip"], "w", zipfile.ZIP_DEFLATED) as z:
            for yol, s in dosyalar.items():
                z.writestr(yol, s)
        # Eski kurulum yerleri kalırsa skill iki kez görünür; Antigravity ~/.agents/skills klasörünü de okur.
        eski = Path({"codex": "~/.agents/skills", "antigravity": "~/.gemini/config/skills"}.get(ad, "/yok")).expanduser()
        for yol in dosyalar if ad in kurulacak and ad != "claude" else []:
            f = eski / yol.removeprefix("vites/skills/")
            f.unlink(missing_ok=True)
            for k in f.parents:
                if k == eski or not k.is_dir() or any(k.iterdir()):
                    break
                k.rmdir()
        print(ad, len(dosyalar), "dosya ->", *hedefler[1:] or ["yalnızca skills/"])

if __name__ == "__main__":
    main()
