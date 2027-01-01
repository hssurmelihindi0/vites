"""Tek kaynaktan üç platform için Türkçe ve İngilizce vites üretir.
python uret.py                    -> skills/, skills-en/ ve dist/ altında paylaşım zip'leri
python uret.py --kur [claude]     -> ayrıca Türkçe sürümü kurar (claude, codex, antigravity; yazılmazsa üçü)
python uret.py --install [claude] -> aynısı, İngilizce sürüm / same, English version
Kural değişikliği: kaynak/ ve kaynak/en/. İngilizce metinler: ingilizce.py.
Varsayılan modeller: aşağıdaki PLATFORMLAR; kullanıcınınki ~/.vites/ayar.md (İngilizcede models.md)."""
import json, re, sys, zipfile
from pathlib import Path
import ingilizce

SURUM = "1.5.0"
DIL = dict(kaynak="kaynak", skills="skills", ek="", ayar="~/.vites/ayar.md")

ISLER = [
    "Birkaç araç çağrılık, az okumalı iş, kısa soru, tek yerde düzeltme",
    "Muhakemesiz iş: tarama, listeleme, veri çıkarma, dosya başına kısa özet, kuralı belli toplu değişiklik, kayıt",
    "Tarifi belli iş, büyük olsa da: kod, test, belge, rapor, nedeni bilinen hata",
    "Mimari karar, nedeni bilinmeyen hata, güvenlik, para, veri kaybı riski, eşzamanlılık, geri alınması zor değişiklik",
]
# ad -> (kaynak dosya, menü açıklaması, mod)
KOMUTLAR = {
    "vites": ("ana", None, "Vitesi sen seç. Görev yalnızca `devam`, `devir`, `kontrol`, `proje` veya `karne` ise ya da `ayar` ile başlıyorsa {{ALTKOMUT}}. `plan` ile başlıyorsa yalnızca planı yaz. `3` ile başlıyorsa vites 3 istenmiştir (`3 dosyayı özetle` gibi işin parçasıysa değildir)."),
    "vites-3": ("ana", "Görevi vites 3 ile yaptırır: zor veya riskli iş", "Vites 3 istendi."),
    "vites-plan": ("ana", "Yalnızca planı ve vitesleri gösterir", "Yalnızca planı yaz. Hiçbir şeyi değiştirme, alt agent açma. Sonunda başlatmak için `{{CAGRI}} <görev>` yazılacağını söyle."),
    "vites-devam": ("ana", "devir.md'de kalan işi sürdürür", "Görev, `.vites/devir.md`deki `Kalan` bölümüdür; kullanıcı ek bir şey yazdıysa ona göre daralt. Not eskimiş olabilir: önce nottaki dosya, yapılan ve kalanları tek komutla bugünkü kodla karşılaştır, uyuşmayanı söyle, kodu esas al. Yapılmış maddeyi yeniden yapma. Biten maddeyi, işi kendin yapsan da, tek düzenlemeyle `Kalan`dan `Yapılanlar`a taşı. Dosya veya kalan yoksa söyle ve dur. Vitesi sen seç."),
    "vites-devir": ("devir", "Bu konuşmadaki işi devir.md'ye yazar", ""),
    "vites-kontrol": ("kontrol", "Son işi başka bir alt agent'a inceletir", ""),
    "vites-proje": ("proje", "Proje notunu çıkarır", ""),
    "vites-ayar": ("ayar", "Viteslerdeki modelleri gösterir, değiştirir", ""),
    "vites-karne": ("karne", "Modellerin başarı kaydını özetler", ""),
}
CAPRAZ = "Yeni bir alt agent'a ({}) görevi, asıl riski, diff komutunu (git yoksa değişen dosyaları ve satır aralıklarını) ve test komutunu ver; yapanın gerekçesini verme. İste: kodu değiştirme; diff'ten ve o riskten başla, başka kodu yalnızca bir şüpheyi doğrulamak için oku, projeyi gezme; test komutunu en fazla bir kez, ayrıca yalnızca küçük, hedefli denemeler çalıştır. Aranan: yarım düzeltme, kaçırılan girdi türü veya sınır, veri kaybı, düzeltmesiz kodda da geçecek test. Üslup değil, yalnızca gerçek hata; en fazla 5 bulgu, her biri tek satır: `dosya:satır · girdi veya sıra · beklenen · olan`; yoksa `bulgu yok`. Bulguları testle veya koddan doğrula."
GOREV = "Görev, kullanıcının mesajında `{}` dışında kalan metindir; komut mesajın başında, ortasında veya sonunda olabilir."

# Claude Code Stop kancası (kaynak/dur.sh). Yol sırası: skill klasörü, eklenti kökü, yandaki vites skill'i, kişisel kurulum.
KANCA = """hooks:
  Stop:
    - hooks:
        - type: command
          shell: bash
          command: 'for f in "${CLAUDE_PLUGIN_ROOT}/dur.sh" "${CLAUDE_PLUGIN_ROOT}/SKILLS/claude/vites/dur.sh" "${CLAUDE_PLUGIN_ROOT}/../vites/dur.sh" "$HOME/.claude/skills/vites/dur.sh"; do [ -f "$f" ] && exec sh "$f"; done; exit 0'
          timeout: 30
"""

def dur():
    """Kancanın seçili dildeki kopyası: yalnızca ayar dosyası ve skill adı değişir."""
    s = (Path(__file__).parent / "kaynak" / "dur.sh").read_text(encoding="utf-8")
    satir = 'AYAR = "ayar.md"; ALT = "vites-altagent"'
    assert s.count(satir) == 1
    return s.replace(satir, f'AYAR = "{Path(DIL["ayar"]).name}"; ALT = "{METIN["altagent"]}"')

PLATFORMLAR = {
    "claude": dict(
        zip="vites-claude.zip", kur="~/.claude/skills",
        sutun=["model", "effort"], modeller=[("haiku", "verme"), ("sonnet", "medium"), ("opus", "high")],
        CAGRI="/vites", PLATFORM="claude", KM="sonnet", KONTROLCU="`sonnet`, effort `high`",
        # Claude Code skill'lerde görsel simge desteklemez; menüde emoji görünür.
        # Komut mesajın sonuna yazılırsa Claude Code yüklemez; bu yüzden ana skill'in açıklaması modele açıktır.
        ACIKLAMA="🕹️ Kullanıcının mesajında /vites geçiyorsa (başta, ortada, sonda) bu skill'i, /vites-… geçiyorsa o addaki skill'i kullan; yoksa kullanma. Görevi zorluğuna uygun modele yaptırır.",
        YUKSEK_EFFORT="Oturum effort'u `xhigh` veya üstüyse `medium` öner.",
        BEKLEME="Alt agent çalışırken durum sorma, mesaj atma, komut çalıştırma, dökümünü açma. Bitince sistem haber verir.",
        BILINEN="haiku;sonnet;opus;fable", YASAKLI="fable",
        MODELIM="Açık modelin adı sistem istemindedir.",
        # @yol: Claude Code dosyayı skill yüklenirken içeri alır; Read ve cat proje dışında izin ister.
        AYAR="Kullanıcının ayarı, varsa burada (yoksa dosyayı arama):\n\n@~/.vites/ayar.md\n\n", ILKKOMUT="",
        LISTE="Agent aracının `model` alanında yazan seçenekler; komut çalıştırma. Sürüm seçilemez, Claude Code o ailenin kendi belirlediği sürümünü açar; sorulursa söyle.",
        YENI="Bitirirken Agent aracının tanımındaki `model` seçeneklerini ayarın `Bilinen: claude` satırıyla karşılaştır; orada olmayan ad yenidir. Araç çağırma. Ayar veya yeni yoksa geç.",
        KOTA="`get_usage` aracı varsa (masaüstü uygulaması) vites 2-3 işi devretmeden önce bir kez kullan; yüklemesi tek komut sınırına girmez.",
        YASAK="`fable`, `xhigh`, `max` kullanma.",
        DEVRET="- Agent aracında `model`i her seferinde yaz, yoksa açık olan model devralınır; bu yüzden `fork` da kullanma. `effort` alanı varsa tablodakini ver.",
    ),
    "codex": dict(
        zip="vites-codex.zip", kur="~/.codex/skills",
        sutun=["model", "effort"], modeller=[("gpt-6-luna", "low"), ("gpt-6.2-sol", "medium"), ("gpt-6.3-astra", "high")],
        CAGRI="$vites", PLATFORM="codex", KM="gpt-6.2-sol", KONTROLCU="`gpt-6.2-sol`, effort `high`",
        ACIKLAMA="Görevi zorluğuna uygun modele yaptırır. Yalnızca $vites ile çağrılınca çalışır.",
        YUKSEK_EFFORT="Oturum effort'u `xhigh` veya üstüyse `medium` öner.",
        BEKLEME="Alt agent çalışırken durum sorma, mesaj atma, komut çalıştırma, dökümünü açma. Tek bekleme yap: `timeout_ms: 3600000` (bitince hemen döner).",
        BILINEN="gpt-6.3-astra;gpt-6.2-astra;gpt-6-astra;gpt-6.2-sol;gpt-6.1-sol;gpt-6-sol;gpt-6.1-terra;gpt-6-luna;gpt-5.6-luna", YASAKLI="-",
        AYAR="Kullanıcının ayarı varsa `~/.vites/ayar.md`dedir; alt agent açmadan veya plan yazmadan önce oku.",
        MODELIM="Açık modeli yalnızca devretmeden hemen önce şu komutla oku; çıktı boşsa bilmiyorsun: `if($env:CODEX_THREAD_ID){gci ~/.codex/sessions -r \"*$env:CODEX_THREAD_ID.jsonl\" -ea 0 | gc -Encoding utf8 | sls '\"type\":\"turn_context\"' | select -Last 1 | % { [regex]::Match($_.Line,'\"model\":\"([^\"]+)\"').Groups[1].Value }}`.",
        ILKKOMUT="ayarı ve yeni modelleri (`$a=gc ~/.vites/ayar.md -Raw -Encoding utf8; $a; if($a){gc ~/.codex/models_cache.json -Raw -Encoding utf8 | ConvertFrom-Json | % models | ? visibility -eq list | ? {!$a.Contains(\";$($_.slug);\")} | % {'YENI '+$_.slug+': '+$_.description}}`), ",
        LISTE="`gc ~/.codex/models_cache.json -Raw -Encoding utf8 | ConvertFrom-Json | % models | ? visibility -eq list | % {$_.slug+': '+$_.description+' ['+($_.supported_reasoning_levels.effort -join ',')+']'}`. Dosyayı yazdırma.",
        YENI="İlk komutun `YENI` satırları yeni modellerdir; yoksa geç.",
        KOTA="`~/.codex/sessions` altındaki en yeni `.jsonl`de son `used_percent` (kalan = 100 - değer; `window_minutes` 10080 haftalıktır). Dosyayı yazdırma. PowerShell: `gci ~/.codex/sessions -r *.jsonl -ea 0 | sort LastWriteTime | select -Last 5 | sls 'used_percent\":[0-9.]+,\"window_minutes\":[0-9]+' | select -Last 1 | % { $_.Matches.Value }`",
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
        BEKLEME="Alt agent çalışırken durum sorma, mesaj atma, komut çalıştırma. Dökümünü açma, araç çağırmayı bırak; bitince sistem seni uyandırır, kaldığın adımdan sürdür.",
        BILINEN="Gemini Neon;Gemini Helium;Gemini Hydrogen;Gemini Carbon;Orchestrator", YASAKLI="Gemini Carbon, Orchestrator",
        AYAR="Kullanıcının ayarı varsa `~/.vites/ayar.md`dedir; alt agent açmadan veya plan yazmadan önce dosya aracıyla değil komutla oku (`gc ~/.vites/ayar.md -Encoding utf8` veya `cat`); proje dışı okumada dosya aracı izne takılır.",
        MODELIM="Açık modeli yalnızca sistem istemin adını seviyesiyle (`(High)` gibi) yazıyorsa bilirsin; tahmin etme.",
        ILKKOMUT="ayarı, ",
        LISTE="`invoke_subagent` aracının `Model` alanında yazan seçenekler (açıklamaları yoktur); komut çalıştırma, `agy models` sandbox'ta çalışmaz.",
        YENI="Bitirirken `invoke_subagent` aracının tanımındaki `Model` seçeneklerini, seviyeleri atıp (`Gemini Neon (High)` → `Gemini Neon`) ayarın `Bilinen: antigravity` satırıyla karşılaştır; orada olmayan `Gemini …` adı yenidir. Araç çağırma. Ayar dosyası veya yeni yoksa geç. Açıklamasını bilmiyorsan `açıklaması yok` yaz.",
        KOTA="`agy usage --json` içinde `gemini-weekly` ve `gemini-5h` için `remaining_fraction` (0.2 = %20). Sandbox'ta çalışmaz.",
        YASAK="Carbon'u hiçbir viteste, yedek olarak veya büyütürken de kullanma; `XHigh` ve `Orchestrator` da verme.",
        DEVRET="""- `invoke_subagent`te `Model`i ayardaki veya tablodaki gibi, parantezdeki seviyeyle ver, yoksa açık olan model devralınır. `TypeName`: yazan veya komut çalıştıran işte `self`, yalnızca okumada `research`.
- Modelleri önceden listeleme, ayardaki veya tablodaki adı doğrudan kullan.""",
    ),
}
METIN = dict(
    vites="Vites", ne_zaman="Ne zaman", verme="verme", kontrol="kontrol", yasak="yasak", bilinen="Bilinen",
    ayar_baslik="# vites ayarı", ayar_not="Değiştirmek için: /vites-ayar (Codex'te $vites-ayar) veya elle.",
    ayar_bilinen="Bilinen modeller yeniden önerilmez.",
    bos=" Başka metin yoksa sor ve dur.", devam="vites-devam", kayit="vites-kayit", altagent="vites-altagent",
    altagent_aciklama="vites alt agent açma ve çapraz kontrol kuralları",
    alt_oku_skill="Skill aracıyla `vites-altagent` skill'ini yükle", alt_oku_dosya="{}/vites/altagent.md dosyasını oku",
    kayit_aciklama="vites alt agent'ının kayıt kuralları",
    alt_skill="Skill aracıyla `vites-<ad>` skill'ini yükle ve uygula", alt_dosya="{}/vites-<ad>/SKILL.md dosyasını oku ve uygula",
    kayit_skill="Skill aracıyla `vites-kayit` skill'ini yükle", kayit_dosya="{}/vites/kayit.md dosyasını oku",
    menu_claude="🕹️ {menu}. Yalnızca {cagri} yazılırsa", menu_antigravity="Yalnızca {cagri} yazılırsa: {menu}",
    kisa="Görevi zorluğuna göre uygun modele yaptırır",
)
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
    "version": SURUM,
    "license": "MIT",
    "logo": "assets/logo.svg",
}

TURKCE = {k: globals()[k] for k in ("DIL", "ISLER", "KOMUTLAR", "CAPRAZ", "GOREV", "METIN", "PLATFORMLAR")}

def dil_sec(kod):
    """Sonraki üretimin dilini seçer; İngilizcede yalnızca çevrilen alanlar değişir."""
    globals().update(TURKCE)
    if kod == "en":
        globals().update({k: getattr(ingilizce, k) for k in TURKCE},
                         PLATFORMLAR={ad: {**p, **ingilizce.PLATFORMLAR[ad]} for ad, p in TURKCE["PLATFORMLAR"].items()})

def tablo(p):
    satir = lambda h: "| " + " | ".join(h) + " |"
    out = [satir([METIN["vites"], METIN["ne_zaman"]] + [f"`{s}`" for s in p["sutun"]]), "|" + "---|" * (2 + len(p["sutun"]))]
    for i, is_ in enumerate(ISLER):
        m = p["modeller"][i - 1] if i else ["-"] * len(p["sutun"])
        out.append(satir([str(i), is_] + [x if x == "-" else METIN["verme"] if x == "verme" else f"`{x}`" for x in m]))
    return "\n".join(out)

def ayar_metni():
    """Ayar dosyasının ilk hâli: varsayılan modeller ve bilinen model listesi."""
    ps = list(PLATFORMLAR.values())
    satir = lambda ad, h: f"| {ad} | " + " | ".join(h) + " |"
    out = [METIN["ayar_baslik"], "", METIN["ayar_not"], "",
           satir(METIN["vites"], [p["PLATFORM"] for p in ps]), "|---|" + "---|" * len(ps)]
    out += [satir(i + 1, [" ".join(x for x in p["modeller"][i] if x != "verme") for p in ps]) for i in range(3)]
    out += [satir(METIN["kontrol"], [p["KONTROLCU"].split(", `Type")[0].replace("`", "").replace(", effort", "") for p in ps]),
            satir(METIN["yasak"], [p["YASAKLI"] for p in ps]), "", METIN["ayar_bilinen"], ""]
    out += [f"- {METIN['bilinen']}: {p['PLATFORM']} ;{p['BILINEN']};" for p in ps]
    return "\n".join(out) + "\n"

def oku(n):
    return (Path(__file__).parent / DIL["kaynak"] / f"{n}.md").read_text(encoding="utf-8")

def doldur(ad, metin, **ek):
    """Platformun yer tutucularını doldurur."""
    p = PLATFORMLAR[ad]
    d = {k: v for k, v in p.items() if k.isupper()}
    d.update(TABLO=tablo(p), M1=p["modeller"][0][0], M2=p["modeller"][1][0], M3=p["modeller"][2][0],
             M1TAM=", ".join(x for x in p["modeller"][0] if x != "verme"), ALTKOMUT=METIN["alt_skill"] if ad == "claude" else METIN["alt_dosya"].format(p["kur"]),
             KAYITOKU=METIN["kayit_skill"] if ad == "claude" else METIN["kayit_dosya"].format(p["kur"]),
             ALTOKU=METIN["alt_oku_skill"] if ad == "claude" else METIN["alt_oku_dosya"].format(p["kur"]),
             AYARMETNI=ayar_metni(), CAPRAZ=CAPRAZ.format(p["KONTROLCU"]), **ek)
    for _ in range(2):  # MOD metninin içinde de yer tutucu var
        metin = re.sub(r"\{\{(\w+)\}\}", lambda m: d[m[1]], metin)
    assert "{{" not in metin, ad
    return metin

def skill(ad, komut):
    """Bir komutun SKILL.md metni."""
    p = PLATFORMLAR[ad]
    kaynak, menu, mod = KOMUTLAR[komut]
    cagri = p["CAGRI"][0] + komut
    gorev = GOREV.format(cagri) + (METIN["bos"] if kaynak == "ana" and komut != METIN["devam"] else "")
    govde = oku(kaynak)
    if komut == "vites-plan":
        govde = govde.split("<!-- plan burada biter -->")[0]
    govde = govde.replace("<!-- plan burada biter -->\n", "")
    govde = doldur(ad, govde, GOREV=gorev, MOD=mod, KAYIT=oku("kayit"))
    aciklama = p["ACIKLAMA"] if menu is None else METIN.get(f"menu_{ad}", "{menu}").format(menu=menu, cagri=cagri)
    on = f"name: {komut}\ndescription: {json.dumps(aciklama, ensure_ascii=False)}\n"
    if ad == "claude" and kaynak in ("ayar", "karne"):
        on += "allowed-tools: Read(~/.vites/**), Edit(~/.vites/**)\n"
    if ad == "claude" and kaynak == "ana" and komut != "vites-plan":  # plan hiçbir şeyi değiştirmez
        on += KANCA.replace("SKILLS", DIL["skills"])
    return f"---\n{on}---\n\n# {komut}\n\n{govde}"

def uret(ad):
    """Kurulum köküne göre dosya yolu -> içerik."""
    kok = Path(__file__).parent
    logo = (kok / "gorsel" / "logo.svg").read_text(encoding="utf-8")
    dosyalar = {f"{k}/SKILL.md": skill(ad, k) for k in KOMUTLAR}
    kayit = oku("kayit")
    # Ana skill her çağrıda okunur; bu ikisi yalnızca gerektiğinde.
    for n, metin in (("kayit", kayit), ("altagent", doldur(ad, oku("altagent")))):
        if ad == "claude":  # Claude Code proje dışındaki dosyayı okumaya izin sorar; skill olarak yüklenince sormaz
            dosyalar[f"{METIN[n]}/SKILL.md"] = f'---\nname: {METIN[n]}\ndescription: "{METIN[n + "_aciklama"]}"\nuser-invocable: false\n---\n\n{metin}'
        else:
            dosyalar[f"vites/{n}.md"] = metin
    if ad == "claude":
        dosyalar["vites/dur.sh"] = dur()
    if ad == "codex":
        for k, (_, menu, _) in KOMUTLAR.items():
            dosyalar[f"{k}/agents/openai.yaml"] = OPENAI_YAML.format(k, menu or METIN["kisa"])
            dosyalar[f"{k}/assets/logo.svg"] = logo
    if ad == "antigravity":  # logonun çevresinde %10 saydam boşluk ister
        dosyalar = {"vites/skills/" + y: s for y, s in dosyalar.items()}
        dosyalar["vites/plugin.json"] = json.dumps({**ANTIGRAVITY_EKLENTI, "description": METIN["kisa"]}, ensure_ascii=False, indent=2) + "\n"
        dosyalar["vites/assets/logo.svg"] = logo.replace('viewBox="0 0 512 512"', 'viewBox="-64 -64 640 640"')
    return dosyalar

def yaz(kok, dosyalar):
    for yol, s in dosyalar.items():
        (kok / yol).parent.mkdir(parents=True, exist_ok=True)
        (kok / yol).write_text(s, encoding="utf-8", newline="\n")

def pazar():
    """Claude Code eklenti listesi: kopya yok, üretilen klasörleri gösterir."""
    eklentiler = []
    for dil, ad, aciklama in (("tr", "vites", "Görevi zorluğuna uygun modele yaptırır (Türkçe)"),
                              ("en", "vites-en", "Hands each task to a model that fits its difficulty (English)")):
        dil_sec(dil)
        eklentiler.append({"name": ad, "source": "./", "description": aciklama, "version": SURUM,
                           "license": "MIT", "skills": [f"./{DIL['skills']}/claude"]})
    liste = {"name": "vites", "owner": {"name": "hssurmelihindi0"}, "description": "vites skill", "plugins": eklentiler}
    return json.dumps(liste, ensure_ascii=False, indent=2) + "\n"

# Artık üretilmeyen komutlar; kurulum eski klasörlerini siler.
KALKAN = ("vites-1", "vites-2")

def kalkan_dosyalar(ad):
    on = "vites/skills/" if ad == "antigravity" else ""
    ekler = ["SKILL.md"] + (["agents/openai.yaml", "assets/logo.svg"] if ad == "codex" else [])
    return [f"{on}{k}/{e}" for k in KALKAN for e in ekler]

def sil(kok, yollar):
    """Yalnızca verilen dosyaları ve boş kalan klasörlerini siler."""
    for yol in yollar:
        f = kok / yol
        f.unlink(missing_ok=True)
        for k in f.parents:
            if k == kok or not k.is_dir() or any(k.iterdir()):
                break
            k.rmdir()

def main():
    kok = Path(__file__).parent
    arg = sys.argv[1:]
    if arg and arg[0] not in ("--kur", "--install") or set(arg[1:]) - set(PLATFORMLAR):
        sys.exit("Kullanım / usage: python uret.py [--kur | --install [claude] [codex] [antigravity]]")
    kurulacak = (arg[1:] or list(PLATFORMLAR)) if arg else []
    kurulan_dil = "en" if arg[:1] == ["--install"] else "tr"
    (kok / "dist").mkdir(exist_ok=True)
    hepsi = {}
    for dil in ("tr", "en"):
        dil_sec(dil)
        for ad, p in PLATFORMLAR.items():
            hepsi[dil, ad] = dosyalar = uret(ad)
            yaz(kok / DIL["skills"] / ad, dosyalar)
            with zipfile.ZipFile(kok / "dist" / p["zip"].replace(".zip", DIL["ek"] + ".zip"), "w", zipfile.ZIP_DEFLATED) as z:
                for yol, s in dosyalar.items():
                    z.writestr(yol, s)
            print(dil, ad, len(dosyalar), "->", f"{DIL['skills']}/{ad}")
    yaz(kok, {".claude-plugin/marketplace.json": pazar()})
    if not kurulacak:
        return
    dil_sec(kurulan_dil)
    ayar = Path(DIL["ayar"]).expanduser()
    if not ayar.exists():  # var olan ayar kullanıcınındır, dokunma
        ayar.parent.mkdir(exist_ok=True)
        ayar.write_text(ayar_metni(), encoding="utf-8", newline="\n")
    for ad in kurulacak:
        dosyalar, oteki = hepsi[kurulan_dil, ad], hepsi["tr" if kurulan_dil == "en" else "en", ad]
        hedef = Path(PLATFORMLAR[ad]["kur"].removesuffix("/vites/skills")).expanduser()
        yaz(hedef, dosyalar)
        kalkan = kalkan_dosyalar(ad)
        sil(hedef, [*(set(oteki) - set(dosyalar)), *kalkan])  # iki dil birlikte kurulursa komutlar iki kez görünür
        # Eski kurulum yerleri kalırsa skill iki kez görünür; Antigravity ~/.agents/skills klasörünü de okur.
        if ad != "claude":
            eski = Path({"codex": "~/.agents/skills", "antigravity": "~/.gemini/config/skills"}[ad]).expanduser()
            sil(eski, [y.removeprefix("vites/skills/") for y in [*dosyalar, *oteki, *kalkan]])
        print(kurulan_dil, ad, "->", hedef)

if __name__ == "__main__":
    main()
