#!/usr/bin/env python3
"""İç sayfaları üretir. Ortak üst menü, footer ve ikonlar index.html'den alınır.
Kullanım (depo kökünden):  python3 tools/build.py
İçerik değiştirmek için aşağıdaki URUNLER / ILCELER listelerini düzenleyip tekrar çalıştırın."""
import re, json, html, os

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
idx = open(os.path.join(KOK, "index.html"), encoding="utf-8").read()

def arasi(bas, son, dahil_son=False):
    i = idx.index(bas); j = idx.index(son, i)
    return idx[i:(j + len(son)) if dahil_son else j]

SPRITE = arasi("<!-- SVG ikon seti -->", "<!-- 1. ÜST MENÜ -->")
UST = arasi("<!-- 1. ÜST MENÜ -->", "<main>")
ALT = arasi('<footer class="alt">', '<script src="assets/site.js')
FORM = arasi('<form class="form"', "</form>", True)
ADIMLAR = '<ol class="adimlar">\n      <li class="adim"><h3>Bize ulaşın</h3><p>WhatsApp\'tan yazın ya da arayın; ihtiyacınız olan ürünü, ölçüyü ve yaklaşık adedi iletin.</p></li>\n      <li class="adim"><h3>Numuneyi inceleyin</h3><p>Mersin içinde numune imkânımızla ürünün kalitesini, ölçüsünü ve dokusunu yerinde görün.</p></li>\n      <li class="adim"><h3>Teklifinizi alın</h3><p>Baskılı veya baskısız tercihinize göre net fiyat ve teslim süresi bilgisini paylaşalım.</p></li>\n      <li class="adim"><h3>Ücretsiz teslim alın</h3><p>Siparişiniz Mersin merkez ve ilçelerdeki adresinize ücretsiz teslim edilir.</p></li>\n    </ol>'
KARTLAR = re.findall(r'<article class="kart">.*?</article>', idx, re.S)

ALAN = "https://www.umutambalajmersin.com/"  # sitenin yayınlandığı alan adı
SURUM = "15"  # CSS/JS değişince artırın; tarayıcı önbelleğini yeniler (index.html içinde de güncelleyin)
TEL = "tel:+905520185032"
TELG = "0552 018 50 32"
e = html.escape

def wa(mesaj, yazi, cls="btn btn-wa"):
    return f'<a class="{cls}" data-wa="{e(mesaj)}" target="_blank" rel="noopener"><svg class="ikon"><use href="#i-wa"/></svg> {yazi}</a>'

def ara(yazi="Hemen Ara: " + TELG, cls="btn btn-sari"):
    return f'<a class="{cls}" href="{TEL}"><svg class="ikon"><use href="#i-tel"/></svg> {yazi}</a>'

def tik(ogeler, iki=False):
    s = f'<ul class="tikli{" iki" if iki else ""}">'
    for o in ogeler:
        if isinstance(o, tuple):
            s += f'<li><svg viewBox="0 0 24 24"><use href="#i-tik"/></svg><div>{o[0]}<span>{o[1]}</span></div></li>'
        else:
            s += f'<li><svg viewBox="0 0 24 24"><use href="#i-tik"/></svg><div>{o}</div></li>'
    return s + "</ul>"

def sss(sorular):
    s = '<div class="sss">'
    for q, a in sorular:
        s += f"<details><summary>{q}</summary><p>{a}</p></details>"
    return s + "</div>"

def sss_ld(sorular):
    d = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<.*?>", "", a)}} for q, a in sorular]}
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>"

def sayfa(dosya, baslik, aciklama, govde, ek_head=""):
    out = f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(baslik)}</title>
<meta name="description" content="{e(aciklama)}">
<meta name="theme-color" content="#0F172A">
<meta property="og:type" content="website">
<meta property="og:locale" content="tr_TR">
<meta property="og:title" content="{e(baslik)}">
<meta property="og:description" content="{e(aciklama)}">
<link rel="icon" href="favicon.png" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="canonical" href="{ALAN}{dosya}">
<link rel="stylesheet" href="assets/site.css?v={SURUM}">
{ek_head}
<!-- Google etiketi (GTM-PRFNSMK6) -->
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-PRFNSMK6"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<!-- Web Portal Faaliyetleri — Ads Takip -->
<script src="https://www.webportalfaaliyetleri.com/ads-takip/tracker.js"
        data-site-key="42c342e946b1db3e01ca9be6"
        data-api="https://uabeahpwhlujxzrsfgfq.supabase.co/functions/v1/ads-takip" async></script>
</head>
<body>

{SPRITE}{UST}<main>
{govde}
</main>

{ALT}<script src="assets/urun-veri.js?v={SURUM}"></script>
<script src="assets/site.js?v={SURUM}"></script>
</body>
</html>
'''
    open(os.path.join(KOK, dosya), "w", encoding="utf-8").write(out)
    print("yazıldı:", dosya)

def kirinti(*parcalar):
    s = '<nav class="kirinti" aria-label="Sayfa yolu"><a href="index.html">Ana Sayfa</a>'
    for ad, link in parcalar[:-1]:
        s += f' <span>›</span> <a href="{link}">{ad}</a>'
    s += f' <span>›</span> <span aria-current="page">{parcalar[-1][0]}</span></nav>'
    return s

def hero(yol, h1, p, butonlar, gorsel=None, alt="", etiket=""):
    g = f'<figure class="gorsel"><img data-gorsel="{gorsel}" alt="{e(alt)}" loading="eager"><figcaption>{etiket}</figcaption></figure>' if gorsel else ""
    return f'''<section class="sayfa-hero">
  <div class="kap{" iki" if gorsel else ""}">
    <div>
      {yol}
      <h1>{h1}</h1>
      <p>{p}</p>
      <div class="hero-btn">{butonlar}</div>
    </div>
    {g}
  </div>
</section>'''

def cta(baslik, alt, mesaj):
    return f'''<section class="bolum" style="padding-top:0">
  <div class="kap"><div class="cta-bant">
    <div><strong>{baslik}</strong>{alt}</div>
    <div class="dugmeler">{wa(mesaj, "WhatsApp'tan Yaz")}{ara("Hemen Ara", "btn btn-koyu")}</div>
  </div></div>
</section>'''

# ------------------------------------------------------------------ VERİ
ORTAK_SSS = [
    ("Sipariş vermeden önce ürünü görebilir miyim?", "Evet. Mersin içinde numune imkânımız var; ürünü yerinde inceleyip kalitesinden ve ölçüsünden emin olduktan sonra sipariş verebilirsiniz."),
    ("Teslimat ücretli mi?", "Mersin içi teslimatlarımız ücretsizdir. Teslim günü ve saati için WhatsApp'tan ya da telefonla bilgi alabilirsiniz."),
    ("Fiyatı nasıl öğrenebilirim?", "Fiyat; ürüne, ölçüye, adede ve baskı olup olmamasına göre değişir. İhtiyacınızı WhatsApp'tan yazın veya <strong>0552 018 50 32</strong>'yi arayın, net fiyatı hemen iletelim."),
]

# Katalog: 3 kategori, 14 ürün. Ürün eklemek/çıkarmak için ilgili "urunler" listesini düzenleyin.
# g (görsel): ("foto", "gorseller/dosya.jpg") ya da ("cizim", sembol, zemin, [renkler], logo_yazisi) -> temsili çizim.
# sek: ana sayfa vitrinindeki filtre sekmeleri (baskisiz / baskili / gida), one: "Öne Çıkanlar" sekmesi.
BOYUT = "Mini, küçük, orta ve büyük boyutlarda."
BOYLAR = ["Mini", "Küçük", "Orta", "Büyük"]
def U(slug, ad, acik, g, kul, olcu=(), sek=(), one=False):
    return dict(slug=slug, ad=ad, acik=acik, g=g, kul=list(kul), olcu=list(olcu), sek=list(sek), one=one)
URUNLER = [
 dict(slug="posetler", ad="Poşetler", kisa="Poşetler", ikon="u-atlet", rozet="Baskısız",
  title="Mersin Poşet: Hışır, Renkli Hışır, Beyaz, Siyah Poşet ve Çerez Torbası | Umut Ambalaj",
  desc="Mersin'de hışır poşet, renkli hışır poşet, beyaz ve siyah poşet, çerez ve bakliyat torbası, rulo ekmek poşeti, fırın poşeti. Mini, küçük, orta ve büyük boy. Mersin içi elden teslimat.",
  giris="Market, manav, fırın ve her türlü esnaf için baskısız poşetler. Hepsi mini, küçük, orta ve büyük boy seçenekleriyle; Mersin içinde elden teslim.",
  ozet="Günlük kullanım için baskısız poşetler; mini, küçük, orta ve büyük boy seçenekleriyle.",
  urunler=[
   U("hisir-poset", "Orijinal Hışır Poşet", BOYUT, ("foto", "gorseller/urun-hisir-poset.jpg"), ["Market", "Manav", "Pazar"], BOYLAR, ["baskisiz"], True),
   U("renkli-hisir-poset", "Renkli Hışır Poşet", BOYUT, ("foto", "gorseller/urun-renkli-hisir-poset.jpg"), ["Market", "Pazar", "Züccaciye"], BOYLAR, ["baskisiz"]),
   U("beyaz-poset", "Beyaz Poşet", BOYUT, ("foto", "gorseller/urun-beyaz-poset.jpg"), ["Market", "Fırın", "Eczane"], BOYLAR, ["baskisiz"], True),
   U("siyah-poset", "Siyah Poşet", BOYUT, ("foto", "gorseller/urun-siyah-poset.jpg"), ["Market", "Kasap", "Tuhafiye"], BOYLAR, ["baskisiz"], True),
   U("cerez-torbasi", "Çerez ve Bakliyat Torbası", BOYUT, ("foto", "gorseller/urun-cerez-bakliyat-torbasi.jpg"), ["Kuruyemişçi", "Bakliyatçı", "Aktar"], BOYLAR, ["baskisiz", "gida"]),
   U("rulo-ekmek-poseti", "Rulo Ekmek Poşeti", "Rulo halinde, koparılarak kullanılan ekmek poşeti.", ("foto", "gorseller/urun-rulo-ekmek-poseti.jpg"), ["Fırın", "Market", "Bakkal"], [], ["baskisiz", "gida"]),
   U("adetli-firin-poseti", "Adetli Fırın Poşeti", "Adetli paketlerde fırın poşeti.", ("foto", "gorseller/urun-adetli-firin-poseti.jpg"), ["Fırın", "Pastane", "Simitçi"], [], ["baskisiz", "gida"]),
  ]),
 dict(slug="baskili-posetler", ad="Baskılı Poşetler", kisa="Baskılı Poşetler", ikon="u-magaza", rozet="Baskılı",
  title="Mersin Baskılı Poşet: Atlet, Mağaza, Baklava Poşeti | Umut Ambalaj",
  desc="Mersin'de firma logolu baskılı atlet poşet, baskılı mağaza poşeti, kulplu baskılı baklava poşeti ve gülen yüz baskılı poşet. Mersin içi elden teslimat.",
  giris="Logonuz, işletme adınız ve telefonunuzla size özel baskılı poşetler. Tasarım çalışmasından baskıya ve teslimata kadar tek muhatapla.",
  ozet="Firma logonuz ve bilgilerinizle size özel baskılı poşetler.",
  urunler=[
   U("baskili-atlet-poset", "Baskılı Atlet Poşet", "Logonuz ve iletişim bilgilerinizle baskılı atlet poşet.", ("foto", "gorseller/urun-baskili-atlet-poset.jpg"), ["Restoran", "Fırın", "Kuruyemişçi"], ["24×45 cm", "28×50 cm", "Özel ölçü"], ["baskili"], True),
   U("baskili-magaza-poseti", "Baskılı Mağaza Poşeti", "Mağaza ve butikler için logo baskılı poşet.", ("foto", "gorseller/urun-baskili-magaza-poseti.jpg"), ["Butik", "Giyim", "Kozmetik"], ["Ölçü isteğe göre"], ["baskili"], True),
   U("baskili-baklava-poseti", "Baskılı Baklava Poşeti (Kulplu)", "Tatlıcı ve baklavacılar için kulplu, baskılı poşet.", ("cizim", "u-kulplu", "", ["#0F172A"], "LOGONUZ"), ["Tatlıcı", "Baklavacı", "Pastane"], ["Ölçü isteğe göre"], ["baskili", "gida"]),
   U("gulen-yuz-baskili-poset", "Gülen Yüz Baskılı Poşet", "Hazır gülen yüz baskılı poşet.", ("foto", "gorseller/urun-gulen-yuz-poset.jpg"), ["Market", "Büfe", "Bakkal"], [], ["baskili"]),
  ]),
 dict(slug="ambalaj-malzemeleri", ad="Ambalaj Malzemeleri", kisa="Ambalaj Malzemeleri", ikon="u-kap", rozet="Gıda & Paket Servis",
  title="Mersin Ambalaj Malzemeleri: Sızdırmaz Kap, Köpük Tabak, Ekmek Kâğıdı, Streç | Umut Ambalaj",
  desc="Mersin'de sızdırmaz kaplar, köpük tabaklar, ekmek kâğıdı ve streç. Restoran, fırın, market ve paket servis için. Mersin içi elden teslimat.",
  giris="Restoran, lokanta, fırın, market ve paket servis yapan işletmelerin her gün kullandığı ambalaj malzemeleri; Mersin içinde elden teslim.",
  ozet="Gıda işletmeleri ve paket servis için günlük ambalaj malzemeleri.",
  urunler=[
   U("sizdirmaz-kaplar", "Sızdırmaz Kaplar", "Paket servis ve gıda saklama için.", ("foto", "gorseller/urun-sizdirmaz-kaplar.jpg"), ["Restoran", "Lokanta", "Paket servis"], [], ["gida"], True),
   U("kopuk-tabaklar", "Köpük Tabaklar", "Gıda sunumu ve paketleme için.", ("foto", "gorseller/urun-kopuk-tabaklar.jpg"), ["Kasap", "Market", "Tatlıcı"], [], ["gida"]),
   U("ekmek-kagidi", "Ekmek Kâğıdı", "Fırın ve unlu mamul paketleme için.", ("cizim", "u-kagit", "", ["#D6B98C"], ""), ["Fırın", "Lokanta", "Büfe"], [], ["gida"]),
   U("strec", "Streç", "Gıda ve ürün sarımı için.", ("cizim", "u-strec", "sari", ["rgba(255,255,255,.92)"], ""), ["Market", "Kasap", "Restoran"], [], ["gida"]),
  ]),
]
TUM = [(u, k) for k in URUNLER for u in k["urunler"]]
BUL = {u["slug"]: (u, k) for u, k in TUM}
# Eski ürün sayfaları -> yeni kategori sayfasına yönlendirme (eski bağlantılar ve reklam adresleri bozulmasın)
YONLENDIR = {
 "atlet-magaza-posetleri.html": "posetler.html",
 "ozel-baskili-kurumsal-ambalaj.html": "baskili-posetler.html",
 "kargo-poseti-koli-bandi-strec-film.html": "ambalaj-malzemeleri.html",
 "kraft-torba-kese-kagidi-gida-ambalaji.html": "ambalaj-malzemeleri.html",
 "kilitli-poset-balonlu-naylon.html": "posetler.html",
 "bez-canta.html": "urunler.html",
 "renkli-poset.html": "posetler.html",
}
# Ana sayfa: hızlı kategori şeridi ve sektör kutuları
HIZLI = ["hisir-poset", "beyaz-poset", "siyah-poset", "renkli-hisir-poset", "baskili-atlet-poset", "baskili-baklava-poseti", "sizdirmaz-kaplar", "strec"]
SEKTORLER = [
 ("Market & Manav", "Günlük satışın vazgeçilmezi poşetler.", ["hisir-poset", "beyaz-poset", "siyah-poset", "strec"]),
 ("Restoran & Kafe", "Paket servis ve mutfak için.", ["sizdirmaz-kaplar", "baskili-atlet-poset", "strec", "kopuk-tabaklar"]),
 ("Fırın & Pastane", "Tezgâhtan müşteriye temiz sunum.", ["rulo-ekmek-poseti", "adetli-firin-poseti", "ekmek-kagidi", "baskili-atlet-poset"]),
 ("Butik & Giyim", "Markanızı taşıyan poşetler.", ["baskili-magaza-poseti", "siyah-poset", "beyaz-poset"]),
 ("Tatlıcı & Baklavacı", "Kutuya uygun kulplu poşetler.", ["baskili-baklava-poseti", "kopuk-tabaklar", "strec"]),
 ("Kuruyemişçi & Büfe", "Tartıdan çıkan ürüne hazır torbalar.", ["cerez-torbasi", "baskili-atlet-poset", "hisir-poset"]),
]

def urun_gorsel(u, etiket=True):
    g = u["g"]
    if g[0] == "foto":
        return '<div class="urun-gorsel"><img src="' + g[1] + '" alt="' + e(u["ad"]) + '" loading="lazy"></div>'
    _, sembol, zemin, renkler, logo = g
    cls = ["", "s2", "s3"]
    sv = "".join('<svg class="' + cls[i] + '" viewBox="0 0 100 120" aria-hidden="true"' + ((' style="color:' + r + '"') if r else "") + '><use href="#' + sembol + '"/></svg>' for i, r in enumerate(renkler))
    lg = ('<span class="logo-yazi">' + logo + '</span>') if logo else ""
    tm = '<span class="temsili">Temsili çizim</span>' if etiket else ""
    return '<div class="urun-gorsel ' + zemin + '" role="img" aria-label="' + e(u["ad"]) + ' (temsili çizim)">' + sv + lg + tm + '</div>'

def urun_karti(u, k, detay=True):
    m = "Merhaba, " + u["ad"] + " için fiyat ve numune bilgisi almak istiyorum."
    kul = '<ul class="kullanim">' + "".join("<li>" + e(x) + "</li>" for x in u["kul"]) + "</ul>"
    olcu = ('<div class="olculer" aria-label="Boyut seçenekleri">' + "".join("<span>" + e(x) + "</span>" for x in u["olcu"]) + "</div>") if u["olcu"] else ""
    sek = " ".join(["tumu"] + u["sek"] + (["one"] if u["one"] else []))
    dty = ('<a class="btn btn-acik btn-kucuk" href="' + u["slug"] + '.html">Detaylar</a>') if detay else ""
    return ('<article class="urun" id="' + u["slug"] + '" data-sek="' + sek + '"><span class="urun-rozet r-' + k["slug"] + '">' + e(k["rozet"]) + '</span>' + urun_gorsel(u) +
            '<div class="urun-ic"><h4>' + e(u["ad"]) + '</h4><p>' + e(u["acik"]) + '</p>' + kul + olcu +
            '<div class="urun-btn">' + wa(m, "Fiyat / Numune İste", "btn btn-wa btn-kucuk") + dty + '</div></div></article>')

def kategori_blok(k, link=True):
    tumu = ('<a class="tumu" href="' + k["slug"] + '.html">' + e(k["ad"]) + ' sayfası →</a>') if link else ""
    kartlar = "".join(urun_karti(u, k, link) for u in k["urunler"])
    return ('<div class="kategori" id="kat-' + k["slug"] + '">\n      <div class="kategori-bas"><h3>' + e(k["ad"]) + '</h3>' + tumu + '<p>' + k["ozet"] + '</p></div>\n'
            '      <div class="urun-izgara">' + kartlar + '</div>\n    </div>')

BASKI_ADIM = [("Logonuzu ve isteğinizi iletin", "WhatsApp'tan logo, yazılar, ölçü ve adet bilgisini gönderin."), ("Tasarım çalışmasını görün", "Baskı ölçüsüne göre hazırlanan çalışmayı inceleyin."), ("Onaylayın, baskıya girsin", "Beğendiğiniz tasarım üretime alınır."), ("Elden teslim alın", "Siparişiniz Mersin içindeki adresinize getirilir.")]
BASKI_GALERI = [("ornek1", "Restoran için logo baskılı atlet poşet", "Restoran Poşeti", 0), ("ornek2", "Unlu mamuller için baskılı poşet", "Fırın & Unlu Mamuller", 0), ("ornek3", "Kuruyemişçi için baskılı poşet", "Kuruyemişçi Poşeti", 0), ("ornek4", "Paketlenmiş, teslimata hazır baskılı poşetler", "Teslimata Hazır", 0), ("ornek5", "Kozmetik mağazası için poşet baskı tasarımı", "Tasarım Çalışması", 1), ("ornek6", "Restoran için poşet baskı tasarımı", "Tasarım Çalışması", 1), ("ornek7", "Pasta fırın için üç tasarım seçeneği", "3 Tasarım Seçeneği", 1)]

# ------------------------------------------------------------------ ANA SAYFAYA YAZILAN BLOKLAR (index.html)
def _yerlestir(metin, ad, icerik):
    a = "<!-- " + ad + ":BAS -->"; b = "<!-- " + ad + ":SON -->"
    i = metin.index(a) + len(a); j = metin.index(b)
    return metin[:i] + "\n" + icerik + "\n" + metin[j:]

_mega = '<div class="mega-panel" id="megaPanel">' + "".join(
    '<div><a class="mega-bas" href="' + k["slug"] + '.html">' + e(k["ad"]) + '</a>' + "".join('<a href="' + u["slug"] + '.html">' + e(u["ad"]) + '</a>' for u in k["urunler"]) + '</div>' for k in URUNLER) + '</div>'
_hizli = '<div class="hizli-izgara">' + "".join(
    '<a class="hizli" href="' + u["slug"] + '.html">' + urun_gorsel(u, False) + '<span>' + e(u["ad"].replace(" (Kulplu)", "")) + '</span></a>' for u, k in TUM) + '</div>'
_sekmeler = [("tumu", "Tümü"), ("one", "Öne Çıkanlar"), ("baskisiz", "Baskısız Poşetler"), ("baskili", "Baskılı Ürünler"), ("gida", "Gıda & Paket Servis")]
_vitrin = ('<section class="bolum" id="urunler">\n  <div class="kap">\n    <div class="baslik">\n      <span class="ust-etiket">Ürün Vitrini</span>\n'
           '      <h2>Ürünlerimiz</h2>\n'
           "      <p>Sekmelerden ürün grubunu seçin; boyut, adet ve fiyat için kartın altındaki butondan WhatsApp'tan yazın.</p>\n    </div>\n"
           '    <div class="sekmeler" role="tablist" aria-label="Ürün filtresi">' + "".join(
               '<button type="button" role="tab" data-filtre="' + a + '" aria-selected="' + ("true" if a == "tumu" else "false") + '">' + b + '</button>' for a, b in _sekmeler) + '</div>\n'
           '    <div class="urun-izgara vitrin" id="vitrin">' + "".join(urun_karti(u, k) for u, k in TUM) + '</div>\n'
           '    <p class="vitrin-alt"><a class="btn btn-koyu" href="urunler.html">Tüm ürünleri kategorilere göre gör →</a></p>\n  </div>\n</section>')
_sektor = '<div class="sektorler">' + "".join(
    '<div class="sektor"><h3>' + e(ad) + '</h3><p>' + e(ac) + '</p><ul>' + "".join('<li><a href="' + s + '.html">' + e(BUL[s][0]["ad"]) + '</a></li>' for s in ss) + '</ul>' +
    wa("Merhaba, " + ad + " işletmem için poşet / ambalaj teklifi almak istiyorum.", "Bu sektör için teklif al", "btn btn-wa btn-kucuk") + '</div>' for ad, ac, ss in SEKTORLER) + '</div>'

_ana = open(os.path.join(KOK, "index.html"), encoding="utf-8").read()
for _ad, _ic in [("MEGA", _mega), ("HIZLI", _hizli), ("KATALOG", _vitrin), ("SEKTOR", _sektor)]:
    _ana = _yerlestir(_ana, _ad, _ic)
open(os.path.join(KOK, "index.html"), "w", encoding="utf-8").write(_ana)
print("güncellendi: index.html (mega menü, ürün bağlantıları, sektörler)")
# Ortak parçaları güncel index.html'den yeniden al
idx = _ana
SPRITE = arasi("<!-- SVG ikon seti -->", "<!-- 1. ÜST MENÜ -->")
UST = arasi("<!-- 1. ÜST MENÜ -->", "<main>")
ALT = arasi('<footer class="alt">', '<script src="assets/urun-veri.js')
FORM = arasi('<form class="form"', "</form>", True)
ADIMLAR = '<ol class="adimlar">\n      <li class="adim"><h3>Bize ulaşın</h3><p>WhatsApp\'tan yazın ya da arayın; ihtiyacınız olan ürünü, ölçüyü ve yaklaşık adedi iletin.</p></li>\n      <li class="adim"><h3>Numuneyi inceleyin</h3><p>Mersin içinde numune imkânımızla ürünün kalitesini, ölçüsünü ve dokusunu yerinde görün.</p></li>\n      <li class="adim"><h3>Teklifinizi alın</h3><p>Baskılı veya baskısız tercihinize göre net fiyat ve teslim süresi bilgisini paylaşalım.</p></li>\n      <li class="adim"><h3>Ücretsiz teslim alın</h3><p>Siparişiniz Mersin merkez ve ilçelerdeki adresinize ücretsiz teslim edilir.</p></li>\n    </ol>'
# Arama kutusu için ürün verisi
_veri = [dict(ad=u["ad"], kat=k["ad"], url=u["slug"] + ".html", ara=" ".join([u["ad"], k["ad"]] + u["kul"])) for u, k in TUM]
_veri += [dict(ad=k["ad"], kat="Kategori", url=k["slug"] + ".html", ara=k["ad"]) for k in URUNLER]
open(os.path.join(KOK, "assets", "urun-veri.js"), "w", encoding="utf-8").write("/* tools/build.py tarafından üretilir */\nwindow.URUN_VERI = " + json.dumps(_veri, ensure_ascii=False) + ";\n")


ILCELER = [
 dict(slug="yenisehir", ad="Yenişehir", ek="'de", ozet="Adresimizin bulunduğu ilçe; numune ve teslimatta kapı komşunuzuz.",
  p=["Umut Poşet ve Ambalaj'ın adresi Yenişehir'de, <strong>Eğriçam Mahallesi 2270 Sokak No:2</strong>'de. İlçedeki işletmeler için bu, numuneyi görmek ve siparişi teslim almak açısından büyük kolaylık demek.",
     "Yenişehir; cadde mağazaları, alışveriş merkezleri çevresindeki butikleri, kafeleri, restoranları ve ofisleriyle Mersin'in en hareketli ticaret bölgelerinden biri. Baskısız poşetten logolu mağaza poşetine, sızdırmaz kaptan streçe kadar ihtiyaçlarınızı karşılıyoruz."],
  isletme=["Butik & Mağaza", "Kafe & Restoran", "Kozmetik", "Eczane", "Market", "E-ticaret"]),
 dict(slug="mezitli", ad="Mezitli", ek="'de", ozet="Sahil boyu kafe, restoran ve butiklere düzenli sevkiyat.",
  p=["Mezitli; sahil şeridindeki kafeleri, restoranları, pastaneleri ve cadde butikleriyle paket servis ve mağaza ambalajına en çok ihtiyaç duyulan ilçelerden biri. Yenişehir'deki adresimizden Mezitli'ye düzenli olarak sevkiyat yapıyoruz.",
     "Paket servis için sızdırmaz kap ve poşet, mağazanız için logolu baskılı poşet; hangisine ihtiyacınız varsa numunesini görüp siparişinizi ücretsiz teslim alabilirsiniz."],
  isletme=["Kafe & Restoran", "Pastane", "Butik", "Market", "Manav", "Kuruyemişçi"]),
 dict(slug="toroslar", ad="Toroslar", ek="'da", ozet="Mahalle esnafı, market, fırın ve pazarcılar için poşet ve ambalaj.",
  p=["Toroslar, Mersin'in merkez ilçelerinden biri ve mahalle esnafının yoğun olduğu bir bölge. Market, bakkal, manav, fırın, kasap ve pazarcıların günlük poşet ihtiyacını baskılı ve baskısız seçeneklerle karşılıyoruz.",
     "Üzerinde dükkânınızın adı ve telefonu olan bir atlet poşet, mahallede sizi tanıtmanın en ekonomik yollarından biridir. Siparişiniz Toroslar'daki iş yerinize ücretsiz teslim edilir."],
  isletme=["Market & Bakkal", "Manav", "Fırın", "Kasap", "Pazarcı", "Züccaciye"]),
 dict(slug="akdeniz", ad="Akdeniz", ek="'de", ozet="Çarşı esnafı, toptancılar ve hal çevresindeki işletmeler için.",
  p=["Akdeniz ilçesi; tarihi çarşısı, hal ve liman çevresindeki işletmeleriyle Mersin ticaretinin kalbi. Çarşı esnafından toptancıya kadar her ölçekte işletmeye poşet ve ambalaj malzemesi ulaştırıyoruz.",
     "Yoğun satış yapan dükkânlar için baskısız atlet poşetlerde düzenli tedarik, markasını öne çıkarmak isteyenler için logolu baskı seçenekleri sunuyoruz. Teslimat Akdeniz'deki adresinize ücretsizdir."],
  isletme=["Çarşı esnafı", "Toptancı", "Kuruyemişçi", "Baharatçı", "Tekstil", "Lokanta"]),
 dict(slug="tarsus", ad="Tarsus", ek="'ta", ozet="Tarsus çarşısına ve işletmelerine Mersin'den düzenli sevkiyat.",
  p=["Tarsus; köklü çarşısı, şalgamcısından cezeryecisine kendine özgü esnafı ve canlı ticaretiyle Mersin'in en büyük ilçelerinden. Tarsus'taki işletmelere de baskılı ve baskısız poşet ile ambalaj ürünlerimizi ulaştırıyoruz.",
     "Yöresel ürün satan işletmeler için üzerinde marka adı bulunan baskılı poşetler, ürünü Tarsus'tan başka şehirlere taşıyan birer tanıtım aracıdır. Teslimat günü için WhatsApp'tan bilgi alabilirsiniz."],
  isletme=["Yöresel ürün", "Tatlıcı", "Lokanta", "Market", "Kuruyemişçi", "Tekstil"]),
 dict(slug="erdemli", ad="Erdemli", ek="'de", ozet="Erdemli ve sahil hattındaki işletmelere poşet ve ambalaj.",
  p=["Erdemli; narenciyesi, seraları ve sahil boyunca uzanan yazlık bölgeleriyle hem tarım hem turizm ilçesi. Market, manav, restoran ve sezonluk işletmelerin poşet ve ambalaj ihtiyacını karşılıyoruz.",
     "Yaz sezonunda artan yoğunluğa hazırlıklı girmek için siparişinizi önceden verebilir, paket servis ambalajlarından atlet poşete kadar ihtiyaçlarınızı tek seferde teslim alabilirsiniz. Teslimat günü için WhatsApp'tan bilgi alın."],
  isletme=["Market", "Manav", "Restoran", "Büfe", "Yazlık işletmeler", "Fırın"]),
 dict(slug="silifke", ad="Silifke", ek="'de", ozet="Silifke ve Taşucu çevresindeki esnafa sevkiyat.",
  p=["Silifke; yoğurdu, çileği ve Taşucu'yla birlikte canlı bir çarşı ve turizm hayatına sahip. Mersin merkezden uzak olsa da Silifke'deki işletmelere poşet ve ambalaj ürünlerimizi ulaştırıyoruz.",
     "Yöresel ürün satan dükkânlar, marketler, restoranlar ve sezonluk işletmeler için baskılı ve baskısız seçenekler mevcut. Sevkiyat planı ve teslim günü için WhatsApp'tan yazmanız yeterli."],
  isletme=["Yöresel ürün", "Market", "Restoran", "Kuruyemişçi", "Manav", "Sezonluk işletmeler"]),
]
DIGER_ILCELER = ["Anamur", "Mut", "Gülnar", "Bozyazı", "Aydıncık", "Çamlıyayla"]

def yan(mesaj, liste_baslik, liste):
    li = "".join(f'<li><a href="{l}">{a}</a></li>' for a, l in liste)
    return f'''<aside class="yan">
      <div class="yan-kart">
        <h3>Hızlı fiyat ve numune</h3>
        <p>İhtiyacınızı yazın, hemen dönüş yapalım. İletişim kişisi: <strong>Metin Tuzlu</strong></p>
        {wa(mesaj, "WhatsApp'tan Teklif Al")}
        {ara()}
        <ul>
          <li><svg viewBox="0 0 24 24"><use href="#i-tik"/></svg> Mersin içi ücretsiz teslimat</li>
          <li><svg viewBox="0 0 24 24"><use href="#i-tik"/></svg> Yerinde numune imkânı</li>
          <li><svg viewBox="0 0 24 24"><use href="#i-tik"/></svg> Baskılı ve baskısız seçenekler</li>
        </ul>
      </div>
      <div class="yan-liste"><h3>{liste_baslik}</h3><ul>{li}</ul></div>
    </aside>'''

def mini_urunler():
    s = '<div class="mini-urunler">'
    for u in URUNLER:
        s += '<a class="mini-urun" href="' + u["slug"] + '.html"><span class="mini-ikon"><svg viewBox="0 0 100 120" aria-hidden="true"><use href="#' + u["ikon"] + '"/></svg></span>' + e(u["kisa"]) + '</a>'
    return s + "</div>"

SIPARIS_P = ('<h2>Nasıl sipariş verilir?</h2><p>WhatsApp\'tan yazın ya da arayın; ihtiyacınız olan ürünü, boyutu ve yaklaşık adedi iletin. '
             'Mersin içindeyseniz numuneyi görün, teklifinizi alın, siparişiniz adresinize elden teslim edilsin. '
             'Ayrıntılar için <a class="ic" href="numune-teslimat.html">Numune &amp; Teslimat</a> sayfasına bakabilirsiniz.</p>')

# ------------------------------------------------------------------ ÜRÜN SAYFALARI (her ürünün kendi sayfası)
GIRIS = {"posetler": "Günlük satış için baskısız, pratik ve ekonomik. ", "baskili-posetler": "Markanızı müşterinizin elinde taşıyan baskılı çözüm. ", "ambalaj-malzemeleri": "Gıda işletmelerinin günlük ambalaj ihtiyacı için. "}
for u, k in TUM:
    mesaj = "Merhaba, " + u["ad"] + " için fiyat ve numune bilgisi almak istiyorum."
    sorular = list(ORTAK_SSS)
    if u["olcu"] == BOYLAR:
        sorular.insert(0, ("Hangi boyutlar var?", u["ad"] + " mini, küçük, orta ve büyük boy seçenekleriyle sunulur. Hangi boyun işinize uygun olduğunu numune üzerinden birlikte belirleyebiliriz."))
    if k["slug"] == "baskili-posetler":
        sorular.insert(0, ("Baskı için ne göndermem gerekiyor?", "Logonuzu (varsa), poşette yer almasını istediğiniz yazıları, istediğiniz ölçüyü ve yaklaşık adedi iletmeniz yeterli."))
    olcu = ("<h2>Boyut seçenekleri</h2>" + '<div class="olculer buyuk">' + "".join("<span>" + e(x) + "</span>" for x in u["olcu"]) + "</div>") if u["olcu"] else ""
    baski = ("<h2>Baskı süreci nasıl işler?</h2>" + tik(BASKI_ADIM)) if k["slug"] == "baskili-posetler" and u["slug"] != "gulen-yuz-baskili-poset" else ""
    benzer = "".join(urun_karti(x, k) for x in k["urunler"] if x is not u)
    diger = [(x["ad"], x["slug"] + ".html") for x in k["urunler"] if x is not u] + [("Tüm ürünler", "urunler.html")]
    ad_kisa = u["ad"].replace(" (Kulplu)", "")
    govde = ('<section class="sayfa-hero"><div class="kap iki"><div>' + kirinti(("Ürünler", "urunler.html"), (k["ad"], k["slug"] + ".html"), (ad_kisa, "")) +
             '<h1>' + e(u["ad"]) + '</h1><p>' + GIRIS[k["slug"]] + e(u["acik"]) + ' Mersin içinde elden teslim.</p><div class="hero-btn">' +
             wa(mesaj, "WhatsApp'tan Fiyat Al") + ara() + '</div></div><div class="urun-buyuk">' + urun_gorsel(u) + '</div></div></section>\n'
             '<section class="bolum"><div class="kap icerik"><div class="yazi">' + olcu +
             '<h2>Kimler kullanıyor?</h2><ul class="kullanim">' + "".join("<li>" + e(x) + "</li>" for x in u["kul"]) + '</ul>' + baski + SIPARIS_P +
             '<h2>Sık sorulan sorular</h2>' + sss(sorular) + '</div>' + yan(mesaj, k["ad"] + " grubundaki diğer ürünler", diger) + '</div></section>\n'
             '<section class="bolum bolum-gri"><div class="kap"><div class="baslik"><h2>' + e(k["ad"]) + ' grubundan diğer ürünler</h2></div><div class="urun-izgara">' + benzer + '</div></div></section>\n')
    govde += cta(e(ad_kisa) + " için teklif alın", "Boyutu ve adedi yazın, fiyatı hemen iletelim.", mesaj)
    sayfa(u["slug"] + ".html", "Mersin " + ad_kisa + " | Umut Poşet ve Ambalaj",
          "Mersin'de " + ad_kisa.lower().replace("i̇", "i") + ". " + u["acik"] + " Numune imkânı ve Mersin içi elden teslimat. 0552 018 50 32", govde, sss_ld(sorular))

# ------------------------------------------------------------------ KATEGORİ SAYFALARI
for k in URUNLER:
    mesaj = "Merhaba, " + k["ad"] + " hakkında bilgi ve fiyat almak istiyorum."
    sorular = list(ORTAK_SSS)
    ek = ""
    if k["slug"] == "posetler":
        sorular.insert(0, ("Hangi boyutlar var?", "Poşetlerimiz mini, küçük, orta ve büyük boy seçenekleriyle sunulur. Hangi boyun işinize uygun olduğunu numune üzerinden birlikte belirleyebiliriz."))
    elif k["slug"] == "baskili-posetler":
        sorular.insert(0, ("Baskılı poşet için ne göndermem gerekiyor?", "Logonuzu (varsa), poşette yer almasını istediğiniz yazıları, istediğiniz ölçüyü ve yaklaşık adedi iletmeniz yeterli. Logonuz yoksa da birlikte bir çalışma hazırlayabiliriz."))
        ek = "<h2>Baskı süreci nasıl işler?</h2>" + tik(BASKI_ADIM) + '<h2>Üretimimizden örnekler</h2><div class="galeri">' + "".join(
            '<figure class="gorsel' + (" tasarim" if t else "") + '"><img data-gorsel="' + g + '" alt="' + e(a) + '" loading="lazy"><figcaption>' + e(c) + '</figcaption></figure>' for g, a, c, t in BASKI_GALERI) + "</div>"
    diger = [(x["kisa"], x["slug"] + ".html") for x in URUNLER if x is not k] + [("Tüm ürünler", "urunler.html")]
    govde = hero(kirinti(("Ürünler", "urunler.html"), (k["kisa"], "")), e(k["ad"]), k["giris"], wa(mesaj, "WhatsApp'tan Teklif Al") + ara())
    govde += ('\n<section class="bolum"><div class="kap">' + kategori_blok(k, False) + '</div></section>\n'
              '<section class="bolum bolum-gri">\n  <div class="kap icerik">\n    <div class="yazi">\n      ' + ek + SIPARIS_P +
              '<h2>Sık sorulan sorular</h2>' + sss(sorular) + '\n    </div>\n    ' + yan(mesaj, "Diğer ürün grupları", diger) + '\n  </div>\n</section>\n')
    govde += cta(e(k["ad"]) + " için teklif alın", "Ürünü, boyutu ve adedi yazın, fiyatı hemen iletelim.", mesaj)
    sayfa(k["slug"] + ".html", k["title"], k["desc"], govde, sss_ld(sorular))

# ------------------------------------------------------------------ ÜRÜNLER (tüm katalog)
katalog = "\n    ".join(kategori_blok(k) for k in URUNLER)
govde = hero(kirinti(("Ürünler", "")), "Poşet ve Ambalaj Ürünlerimiz",
             "Baskısız poşetler, firma logolu baskılı poşetler ve ambalaj malzemeleri. Ürünün altındaki butondan WhatsApp'tan sorun ya da hemen arayın.",
             wa("Merhaba, ürünleriniz hakkında bilgi ve fiyat almak istiyorum.", "WhatsApp'tan Teklif Al") + ara())
govde += '\n<section class="bolum"><div class="kap">\n    ' + katalog + '\n</div></section>\n'
govde += cta("Aradığınız ürünü bulamadınız mı?", "Listede olmayan poşet ve ambalaj ürünleri için de bize yazın.", "Merhaba, sitenizde göremediğim bir ürün hakkında bilgi almak istiyorum: ")
sayfa("urunler.html", "Ürünler: Poşet, Baskılı Poşet ve Ambalaj Malzemeleri | Umut Ambalaj Mersin",
      "Mersin'de hışır, renkli hışır, beyaz ve siyah poşet, çerez ve bakliyat torbası, baskılı atlet ve mağaza poşeti, baklava poşeti, sızdırmaz kap, köpük tabak, ekmek kâğıdı ve streç.", govde)

# ------------------------------------------------------------------ ESKİ ADRESLER -> YÖNLENDİRME
for eski, yeni in YONLENDIR.items():
    open(os.path.join(KOK, eski), "w", encoding="utf-8").write(
        '<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><title>Umut Poşet ve Ambalaj</title>'
        '<meta name="robots" content="noindex"><link rel="canonical" href="' + ALAN + yeni + '">'
        '<meta http-equiv="refresh" content="0; url=' + yeni + '"></head>'
        '<body><p><a href="' + yeni + '">Sayfa taşındı, devam etmek için tıklayın.</a></p></body></html>\n')
    print("yönlendirme:", eski, "->", yeni)

# ------------------------------------------------------------------ İLÇE SAYFALARI
for il in ILCELER:
    ad = il["ad"]; yer = ad + il["ek"]
    mesaj = f"Merhaba, {ad} ilçesindeyim. Poşet / ambalaj ürünleriniz için bilgi ve fiyat almak istiyorum."
    sorular = [(f"{yer} teslimat ücretli mi?", f"Hayır. Mersin içi teslimatlarımız ücretsizdir; {ad} da buna dahildir. Teslim günü için WhatsApp'tan bilgi alabilirsiniz."),
               (f"{yer} numune görebilir miyim?", "Mersin içinde numune imkânımız var. İlgilendiğiniz ürünü yazın, numune için sizinle iletişime geçelim."),
               ORTAK_SSS[2]]
    diger = [(x["ad"] + " poşet ve ambalaj", x["slug"] + "-poset-ambalaj.html") for x in ILCELER if x is not il]
    govde = hero(kirinti(("Hizmet Bölgeleri", "hizmet-bolgeleri.html"), (ad, "")),
                 f"{yer} Baskılı ve Baskısız Poşet, Ambalaj", il["ozet"] + " Mersin içi numune imkânı ve ücretsiz teslimat.",
                 wa(mesaj, "WhatsApp'tan Teklif Al") + ara())
    govde += f'''
<section class="bolum">
  <div class="kap icerik">
    <div class="yazi">
      <h2>{ad} işletmeleri için poşet ve ambalaj</h2>
      <p>{il["p"][0]}</p>
      <p>{il["p"][1]}</p>
      <h2>{yer} hangi işletmelere hizmet veriyoruz?</h2>
      <ul class="kullanim">{"".join(f"<li>{e(k)}</li>" for k in il["isletme"])}</ul>
      <h2>{ad} için ürünlerimiz</h2>
      {mini_urunler()}
      <h2>{ad} teslimatında avantajlar</h2>
      {tik([("Ücretsiz teslimat", f"Siparişiniz {ad} ilçesindeki iş yerinize teslimat ücreti olmadan getirilir."), ("Numune imkânı", "Ürünü görmeden sipariş vermek zorunda değilsiniz."), ("Baskılı ve baskısız seçenek", "Logolu özel baskı ya da hazır baskısız ürünler."), ("Doğrudan yetkiliyle iletişim", "Metin Tuzlu: 0552 018 50 32")], True)}
      <h2>{ad} haritası</h2>
      <div class="harita acik"><iframe title="{ad}, Mersin haritası" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={ad.replace("ş","%C5%9F").replace("Ş","%C5%9E")}%2C%20Mersin&output=embed"></iframe></div>
      <h2>Sık sorulan sorular</h2>
      {sss(sorular)}
    </div>
    {yan(mesaj, "Diğer hizmet bölgeleri", diger)}
  </div>
</section>
''' + cta(f"{yer} poşet ve ambalaj siparişi", "Ürünü ve adedi yazın, teslimat gününü birlikte planlayalım.", mesaj)
    sayfa(il["slug"] + "-poset-ambalaj.html", f"{ad} Poşet ve Ambalaj | Umut Ambalaj Mersin",
          f"{yer} baskılı ve baskısız poşet ve ambalaj malzemeleri. {ad} için numune imkânı ve ücretsiz teslimat. 0552 018 50 32", govde, sss_ld(sorular))

# ------------------------------------------------------------------ HİZMET BÖLGELERİ
bk = "".join(f'<a class="bolge-kart" href="{il["slug"]}-poset-ambalaj.html"><h3><svg viewBox="0 0 24 24"><use href="#i-konum"/></svg> {il["ad"]}</h3><p>{il["ozet"]}</p><span>{il["ad"]} sayfası →</span></a>' for il in ILCELER)
dg = "".join(f'<li><svg viewBox="0 0 24 24"><use href="#i-konum"/></svg> {d}</li>' for d in DIGER_ILCELER)
m = "Merhaba, bulunduğum ilçeye teslimat ve numune hakkında bilgi almak istiyorum. İlçe: "
govde = hero(kirinti(("Hizmet Bölgeleri", "")), "Mersin Merkez ve Tüm İlçelere Poşet ve Ambalaj Sevkiyatı",
             "Yenişehir'deki adresimizden Mersin'in merkez ilçelerine ve çevre ilçelere düzenli sevkiyat yapıyoruz. Mersin içi numune imkânı ve ücretsiz teslimat.",
             wa(m, "İlçeme Teslimatı Sor") + ara(), "bolge", "Sevkiyata hazır koliler ve ambalaj malzemeleri", "Mersin geneline sevkiyat")
govde += f'''
<section class="bolum">
  <div class="kap">
    <div class="baslik"><span class="ust-etiket">Hizmet Ağı</span><h2>İlçenizi seçin</h2><p>İşletmenizin bulunduğu ilçeye özel bilgileri inceleyin.</p></div>
    <div class="bolge-kartlar">{bk}</div>
    <div class="baslik" style="margin:56px 0 0"><h2 style="font-size:1.4rem">Diğer Mersin ilçeleri</h2><p>Aşağıdaki ilçelere sevkiyat için de bize yazabilirsiniz.</p></div>
    <ul class="ilceler">{dg}</ul>
    <div class="vurgu-kutu" style="max-width:720px"><strong>Mersin içi numune gösterimi + ücretsiz teslimat</strong><span>Ürünü yerinde görün, beğenin; siparişinizi teslimat ücreti ödemeden teslim alın.</span></div>
  </div>
</section>
''' + cta("İlçenize teslimatı hemen planlayalım", "İlçenizi ve ihtiyacınızı yazmanız yeterli.", m)
sayfa("hizmet-bolgeleri.html", "Hizmet Bölgeleri: Mersin ve İlçeleri Poşet, Ambalaj Sevkiyatı | Umut Ambalaj",
      "Yenişehir, Mezitli, Toroslar, Akdeniz, Tarsus, Erdemli, Silifke ve diğer Mersin ilçelerine poşet ve ambalaj sevkiyatı. Ücretsiz teslimat.", govde)

# ------------------------------------------------------------------ NUMUNE & TESLİMAT
nm = "Merhaba, Mersin içi numune talebinde bulunmak istiyorum."
ns = [("Numuneyi nasıl görebilirim?", "Mersin içinde numune imkânımız var. İlgilendiğiniz ürünü WhatsApp'tan yazın ya da arayın; numuneyi size nasıl ulaştıracağımızı birlikte planlayalım."),
      ("Hangi ilçelere teslimat yapıyorsunuz?", "Mersin merkez (Yenişehir, Mezitli, Toroslar, Akdeniz) ile Tarsus, Erdemli, Silifke ve diğer Mersin ilçelerine sevkiyat yapıyoruz."),
      ORTAK_SSS[1], ORTAK_SSS[2]]
govde = hero(kirinti(("Numune & Teslimat", "")), "Önce Numuneyi Görün, Siparişiniz Ücretsiz Gelsin",
             "Mersin içinde ürünü elinize almadan sipariş vermek zorunda değilsiniz. Numuneyi gösterelim, siparişinizi kapınıza ücretsiz teslim edelim.",
             wa(nm, "WhatsApp'tan Numune İste") + ara())
govde += f'''
<section class="bolum bolum-koyu"><div class="kap">
  <div class="baslik"><span class="ust-etiket">Nasıl İşliyor?</span><h2>Dört adımda sipariş</h2></div>
  {ADIMLAR}
</div></section>
<section class="bolum">
  <div class="kap icerik">
    <div class="yazi">
      <h2>Numune neden önemli?</h2>
      <p>Poşetin kalınlığı, çantanın dokusu, torbanın ölçüsü fotoğraftan tam anlaşılmaz. Yanlış ürünü yüksek adette almak, hem para hem zaman kaybıdır. Bu yüzden Mersin içindeki müşterilerimize ürünü önce görme imkânı sunuyoruz.</p>
      <h2>Teslimat</h2>
      {tik([("Mersin içi ücretsiz teslimat", "Siparişiniz iş yerinize teslimat ücreti olmadan getirilir."), ("Merkez ve tüm ilçeler", "Yenişehir, Mezitli, Toroslar, Akdeniz, Tarsus, Erdemli, Silifke ve diğer ilçeler."), ("Düzenli sevkiyat", "Sürekli kullandığınız ürünlerde ihtiyacınız oldukça yazmanız yeterli.")])}
      <p style="margin-top:14px">İlçenize özel bilgi için <a class="ic" href="hizmet-bolgeleri.html">Hizmet Bölgeleri</a> sayfasına bakabilirsiniz.</p>
      <h2>Sık sorulan sorular</h2>
      {sss(ns)}
    </div>
    {yan(nm, "Ürünler", [(x["kisa"], x["slug"] + ".html") for x in URUNLER])}
  </div>
</section>
''' + cta("Numune talebiniz mi var?", "Hangi ürünle ilgilendiğinizi yazın, hemen dönüş yapalım.", nm)
sayfa("numune-teslimat.html", "Numune ve Ücretsiz Teslimat | Umut Poşet ve Ambalaj Mersin",
      "Mersin içinde poşet ve ambalaj ürünlerinde numune imkânı ve ücretsiz teslimat. Sipariş adımları ve sık sorulan sorular.", govde, sss_ld(ns))

# ------------------------------------------------------------------ İLETİŞİM
HARITA_Q = "E%C4%9Fri%C3%A7am%20Mah.%202270%20Sk.%20No%3A2%20Yeni%C5%9Fehir%20Mersin"
im = "Merhaba, web sitenizden ulaşıyorum. Bilgi almak istiyorum."
govde = hero(kirinti(("İletişim", "")), "Bize Ulaşın",
             "Fiyat, numune ve sipariş için WhatsApp'tan yazın, arayın ya da formu doldurun. İletişim kişisi: Metin Tuzlu.",
             wa(im, "WhatsApp'tan Yaz") + ara())
govde += f'''
<section class="bolum">
  <div class="kap iletisim-acik">
    <div>
      <div class="ilet-kart acik">
        <h3>Umut Poşet ve Ambalaj</h3>
        <ul class="ilet-liste">
          <li><span class="daire"><svg viewBox="0 0 24 24"><use href="#i-kisi"/></svg></span><div><small>İletişim Kişisi</small><strong>Metin Tuzlu</strong></div></li>
          <li><span class="daire"><svg viewBox="0 0 24 24"><use href="#i-tel"/></svg></span><div><small>Telefon &amp; WhatsApp</small><a href="{TEL}">{TELG}</a></div></li>
          <li><span class="daire"><svg viewBox="0 0 24 24"><use href="#i-konum"/></svg></span><div><small>Adres</small><strong>Eğriçam Mah. 2270 Sk. No:2<br>Yenişehir / Mersin</strong></div></li>
          <li><span class="daire"><svg viewBox="0 0 24 24"><use href="#i-insta"/></svg></span><div><small>Instagram</small><a href="https://www.instagram.com/umut.poset.ambalaj" target="_blank" rel="noopener">@umut.poset.ambalaj</a></div></li>
        </ul>
        <div class="ilet-btn">
          {wa(im, "WhatsApp'tan Yaz")}
          {ara("Hemen Ara")}
          <a class="btn btn-cizgi" href="https://www.google.com/maps/dir/?api=1&destination={HARITA_Q}" target="_blank" rel="noopener"><svg class="ikon"><use href="#i-konum"/></svg> Yol Tarifi Al</a>
          <a class="btn btn-insta" href="https://www.instagram.com/umut.poset.ambalaj" target="_blank" rel="noopener"><svg class="ikon"><use href="#i-insta"/></svg> Instagram'da İncele</a>
        </div>
      </div>
      <div class="harita acik" style="margin-top:20px"><iframe title="Umut Poşet ve Ambalaj konumu" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={HARITA_Q}&output=embed"></iframe></div>
    </div>
    {FORM}
  </div>
</section>
'''
sayfa("iletisim.html", "İletişim | Umut Poşet ve Ambalaj, Yenişehir Mersin",
      "Umut Poşet ve Ambalaj iletişim: 0552 018 50 32 (telefon ve WhatsApp), Eğriçam Mah. 2270 Sk. No:2 Yenişehir / Mersin. Yol tarifi ve hızlı teklif formu.", govde)

# ------------------------------------------------------------------ SITEMAP + ROBOTS
import glob
sayfalar = ["index.html"] + sorted(f for f in (os.path.basename(x) for x in glob.glob(os.path.join(KOK, "*.html"))) if f != "index.html" and f not in YONLENDIR)
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for f in sayfalar:
    sm += "  <url><loc>" + ALAN + ("" if f == "index.html" else f) + "</loc></url>\n"
open(os.path.join(KOK, "sitemap.xml"), "w", encoding="utf-8").write(sm + "</urlset>\n")
open(os.path.join(KOK, "robots.txt"), "w", encoding="utf-8").write("User-agent: *\nAllow: /\n\nSitemap: " + ALAN + "sitemap.xml\n")
print("yazıldı: sitemap.xml, robots.txt")
