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
ALT = arasi('<footer class="alt">', '<script src="assets/site.js">')
FORM = arasi('<form class="form"', "</form>", True)
ADIMLAR = arasi('<ol class="adimlar">', "</ol>", True)
KARTLAR = re.findall(r'<article class="kart">.*?</article>', idx, re.S)

ALAN = "https://www.umutambalajmersin.com/"  # sitenin yayınlandığı alan adı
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
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230F172A'/%3E%3Cpath d='M18 16v20a14 14 0 0 0 28 0V16h-9v20a5 5 0 0 1-10 0V16z' fill='%23FACC15'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="canonical" href="{ALAN}{dosya}">
<link rel="stylesheet" href="assets/site.css">
{ek_head}
</head>
<body>

{SPRITE}{UST}<main>
{govde}
</main>

{ALT}<script src="assets/site.js"></script>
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

URUNLER = [
 dict(slug="atlet-magaza-posetleri", ad="Baskılı & Baskısız Atlet / Mağaza Poşetleri", kisa="Atlet / Mağaza Poşetleri", gorsel="poset",
  alt="Paketli baskısız beyaz atlet poşetler", etiket="Atlet / Mağaza Poşeti",
  title="Mersin Baskılı ve Baskısız Atlet Poşet, Mağaza Poşeti | Umut Ambalaj",
  desc="Mersin'de firma logolu baskılı atlet poşet, baskısız beyaz ve siyah atlet poşet, mağaza poşetleri. Mersin içi numune ve ücretsiz teslimat. 0552 018 50 32",
  giris="Marketin, manavın, fırının ve butiğin her gün elinden geçen ürün. Firma logonuzla baskılı ya da düz renk baskısız atlet ve mağaza poşetlerini Mersin içinde adresinize ücretsiz teslim ediyoruz.",
  p=["Poşet, müşterinizin dükkândan çıkarken elinde taşıdığı reklamınızdır. Üzerinde adınız, logonuz ve telefonunuz olan bir poşet, sokakta sizi tanıtmaya devam eder. Sade ve ekonomik bir çözüm arıyorsanız baskısız beyaz ve siyah atlet poşetlerimiz her zaman hazır.",
     "Örnek çalışmalarımızda <strong>24×45 cm</strong> ve <strong>28×50 cm</strong> gibi ölçüler kullandık. İşletmenizde sattığınız ürüne göre hangi ebadın uygun olduğunu birlikte belirleriz."],
  cesit=[("Firma logolu baskılı atlet poşet", "Logonuz, işletme adınız ve iletişim bilgilerinizle."), ("Baskısız beyaz atlet poşet", "Günlük kullanım için sade ve ekonomik."), ("Baskısız siyah atlet poşet", "İçini göstermeyen koyu renk seçenek."), ("Mağaza ve butik poşetleri", "Tekstil, ayakkabı ve hediyelik satışları için.")],
  kullanim=["Market", "Manav", "Fırın & Pastane", "Kuruyemişçi", "Restoran", "Butik", "Eczane", "Züccaciye", "Kozmetik"],
  galeri=[("ornek1", "Restoran için logo baskılı atlet poşet", "Restoran Poşeti", 0), ("ornek2", "Unlu mamuller için baskılı poşet", "Fırın & Unlu Mamuller", 0), ("ornek3", "Kuruyemişçi için baskılı poşet", "Kuruyemişçi Poşeti", 0), ("ornek8", "Baskısız siyah atlet poşet", "Baskısız Siyah", 1)],
  sss=[("Baskılı poşet için ne göndermem gerekiyor?", "Logonuzu (varsa), poşette yer almasını istediğiniz yazıları, istediğiniz ölçüyü ve yaklaşık adedi iletmeniz yeterli. Logonuz yoksa da birlikte bir çalışma hazırlayabiliriz.")]),
 dict(slug="bez-canta", ad="Bez Çanta (Ham Bez, Tela, Baskılı / Baskısız)", kisa="Bez Çanta", gorsel="bezcanta",
  alt="Ham bez çanta", etiket="Ham Bez & Tela Çanta",
  title="Mersin Bez Çanta: Ham Bez, Tela, Baskılı ve Baskısız | Umut Ambalaj",
  desc="Mersin'de ham bez çanta ve tela çanta; logo baskılı veya baskısız. Butik, fuar, promosyon ve mağazalar için. Numune imkânı, Mersin içi ücretsiz teslimat.",
  giris="Tekrar tekrar kullanılan, markanızı aylarca sokakta taşıyan çanta. Ham bez ve tela çantaları logo baskılı ya da sade olarak hazırlıyor, Mersin içinde ücretsiz teslim ediyoruz.",
  p=["Bez çanta tek kullanımlık değildir; müşteriniz onu pazara, işe, okula götürür. Bu yüzden üzerine basılan logo, sıradan bir poşetten çok daha uzun süre görünür kalır. Mağaza açılışları, kampanyalar, fuarlar ve kurumsal hediyeler için güçlü bir tanıtım aracıdır.",
     "Ham bez doğal ve sağlam dokusuyla, tela çanta ise hafifliği ve ekonomik oluşuyla tercih edilir. Hangisinin işletmenize uygun olduğuna numuneyi elinize alarak karar verebilirsiniz."],
  cesit=[("Ham bez çanta", "Doğal dokulu, dayanıklı, uzun ömürlü."), ("Tela çanta", "Hafif ve ekonomik; yüksek adetli dağıtımlar için."), ("Logo baskılı bez çanta", "Markanıza özel baskıyla."), ("Baskısız bez çanta", "Sade kullanım için.")],
  kullanim=["Butik", "Kitabevi", "Kozmetik", "Fuar & Etkinlik", "Promosyon", "Açılış & Kampanya", "Dernek & Kurum"],
  galeri=[], sss=[("Bez çantaya kendi logomu bastırabilir miyim?", "Evet. Logonuzu ve istediğiniz adedi iletin; baskılı bez çanta için size bilgi ve fiyat verelim.")]),
 dict(slug="kargo-poseti-koli-bandi-strec-film", ad="Kargo Poşetleri, Koli Bandı ve Streç Filmler", kisa="Kargo Poşeti, Koli Bandı, Streç Film", gorsel="kargo",
  alt="Koli bandı ile kapatılmış kargo kolileri", etiket="Kargo & Sevkiyat",
  title="Mersin Kargo Poşeti, Koli Bandı ve Streç Film | Umut Ambalaj",
  desc="Mersin'de e-ticaret ve sevkiyat için kargo poşeti, koli bandı ve streç film. Mersin içi ücretsiz teslimat ve numune imkânı. Hemen arayın: 0552 018 50 32",
  giris="Gönderiniz müşterinize nasıl ulaşırsa markanız öyle hatırlanır. Kargo poşeti, koli bandı ve streç film ihtiyacınızı tek siparişle karşılayın; Mersin içinde ücretsiz teslim edelim.",
  p=["İnternetten satış yapan işletmeler için paketleme malzemesi sürekli tükenen bir kalemdir. Kargo poşeti, koli bandı ve streç filmi ayrı ayrı yerlerden aramak yerine tek adresten düzenli olarak temin edebilirsiniz.",
     "Tekstil gibi kırılmayan ürünler için kargo poşeti hızlı ve ekonomik bir çözümdür. Koliyle gönderim yapıyorsanız sağlam bir bant, palet ya da toplu ürün sevk ediyorsanız streç film işinizi güvenceye alır."],
  cesit=[("Kargo poşetleri", "Tekstil ve kırılmayan ürün gönderileri için."), ("Koli bantları", "Kolilerin güvenle kapatılması için."), ("Streç filmler", "Palet ve toplu ürün sarımı için.")],
  kullanim=["E-ticaret", "Butik & Tekstil", "Kargo şubeleri", "Depo", "Toptancı", "Nakliye", "Taşınma"],
  galeri=[], sss=[("Düzenli sipariş verebilir miyim?", "Evet. Mersin merkez ve ilçelere düzenli sevkiyat yapıyoruz; ihtiyacınız oldukça WhatsApp'tan yazmanız yeterli.")]),
 dict(slug="kraft-torba-kese-kagidi-gida-ambalaji", ad="Kraft Torba, Kese Kâğıdı ve Gıda / Paket Servis Ambalajları", kisa="Kraft Torba, Kese Kâğıdı, Gıda Ambalajı", gorsel="kraft",
  alt="Paket servis kutu ve kapları", etiket="Gıda & Paket Servis",
  title="Mersin Kraft Torba, Kese Kâğıdı ve Paket Servis Ambalajı | Umut Ambalaj",
  desc="Mersin'de restoran, kafe, fırın ve kuruyemişçiler için kraft torba, kese kâğıdı ve gıda / paket servis ambalajları. Numune ve ücretsiz teslimat.",
  giris="Paket servisin müşterinin kapısına nasıl gittiği, lezzetin kendisi kadar önemlidir. Kraft torba, kese kâğıdı ve gıda ambalajlarını Mersin içinde işletmenize ücretsiz teslim ediyoruz.",
  p=["Restoran, kafe, fırın, pastane ve kuruyemişçiler için ambalaj her gün kullanılan bir sarf malzemesidir. Yoğun saatte torbanın bitmesi ya da siparişin özensiz bir poşetle gitmesi istenmeyen durumlardır; düzenli tedarik bu yüzden önemlidir.",
     "Kraft torbalar doğal görünümüyle paket servise şık bir hava katar, kese kâğıtları tezgâh satışında pratik bir çözümdür. Kullanacağınız ürüne uygun ambalajı numune üzerinden birlikte seçebiliriz."],
  cesit=[("Kraft torbalar", "Paket servis ve gel-al siparişleri için."), ("Kese kâğıtları", "Fırın, pastane, kuruyemiş ve tezgâh satışı için."), ("Gıda ve paket servis ambalajları", "Restoran ve kafelerin günlük ihtiyaçları için.")],
  kullanim=["Restoran", "Kafe", "Fırın & Pastane", "Kuruyemişçi", "Tatlıcı", "Büfe", "Paket servis"],
  galeri=[], sss=[("Kraft torbaya logo bastırabilir miyim?", "İşletmenize özel baskı talepleriniz için <a class=\"ic\" href=\"ozel-baskili-kurumsal-ambalaj.html\">özel baskılı ambalaj</a> sayfamıza göz atın veya doğrudan WhatsApp'tan yazın.")]),
 dict(slug="kilitli-poset-balonlu-naylon", ad="Kilitli Poşet, Balonlu Naylon ve Koruyucu Ambalajlar", kisa="Kilitli Poşet, Balonlu Naylon", gorsel="balonlu",
  alt="Balonlu naylon koruyucu ambalaj", etiket="Koruyucu Ambalaj",
  title="Mersin Kilitli Poşet, Balonlu Naylon ve Koruyucu Ambalaj | Umut Ambalaj",
  desc="Mersin'de kilitli poşet, balonlu naylon ve koruyucu ambalaj malzemeleri. Kırılacak ürünler ve küçük parçalar için. Mersin içi ücretsiz teslimat.",
  giris="Kırılan bir ürün hem iade hem müşteri kaybı demektir. Balonlu naylon, kilitli poşet ve koruyucu ambalajlarla ürünlerinizi güvenle saklayın ve gönderin.",
  p=["Cam, seramik, elektronik gibi hassas ürünlerde koruyucu ambalaj, ürünün kendisinden çok daha ucuza gelen bir sigortadır. Balonlu naylon darbeyi emer; ürününüz kargoda ve taşınmada zarar görmeden yerine ulaşır.",
     "Kilitli poşetler ise takı, aksesuar, vida, yedek parça ve numune gibi küçük ürünleri düzenli ve temiz tutar; açılıp tekrar kapatılabildiği için depoda ve tezgâhta büyük kolaylık sağlar."],
  cesit=[("Balonlu naylon", "Kırılacak ve hassas ürünlerin sarımı için."), ("Kilitli poşetler", "Küçük parça, takı, aksesuar ve numuneler için."), ("Koruyucu ambalajlar", "Sevkiyat ve depolamada ek koruma için.")],
  kullanim=["Elektronik", "Cam & Züccaciye", "Takı & Aksesuar", "Yedek parça", "E-ticaret", "Taşınma", "Hırdavat"],
  galeri=[], sss=[]),
 dict(slug="ozel-baskili-kurumsal-ambalaj", ad="Özel Baskılı Kurumsal Ambalaj Çözümleri", kisa="Özel Baskılı Kurumsal Ambalaj", gorsel="kurumsal",
  alt="Teslimata hazır paketlenmiş logo baskılı poşetler", etiket="Özel Baskılı Ambalaj",
  title="Mersin Özel Baskılı Poşet ve Kurumsal Ambalaj | Umut Ambalaj",
  desc="Mersin'de logonuzla özel baskılı poşet, bez çanta ve kurumsal ambalaj. Tasarım çalışması, numune imkânı ve Mersin içi ücretsiz teslimat. 0552 018 50 32",
  giris="Logonuz, renkleriniz ve iletişim bilgilerinizle size özel ambalaj. Tasarım çalışmasından baskıya ve teslimata kadar süreci tek muhatapla, zahmetsizce tamamlayın.",
  p=["Her işletmenin bir poşeti olabilir; ama müşterinin aklında kalan, üzerinde markası olandır. Özel baskılı ambalaj, küçük bir esnafı da büyük bir zinciri de müşterisinin gözünde bir adım öne taşır.",
     "Süreç basit: logonuzu ve isteğinizi iletirsiniz, biz baskı ölçüsüne uygun tasarım çalışmasını hazırlarız. Aşağıdaki örneklerde görebileceğiniz gibi aynı işletme için birden fazla tasarım seçeneği sunduğumuz da olur; siz hangisini beğenirseniz baskıya o girer."],
  cesit=[("Logonuzu ve isteğinizi iletin", "WhatsApp'tan logo, yazılar, ölçü ve adet bilgisini gönderin."), ("Tasarım çalışmasını görün", "Baskı ölçüsüne göre hazırlanan çalışmayı inceleyin."), ("Onaylayın, baskıya girsin", "Beğendiğiniz tasarım üretime alınır."), ("Ücretsiz teslim alın", "Siparişiniz Mersin içindeki adresinize getirilir.")],
  cesit_baslik="Özel baskı süreci nasıl işler?",
  kullanim=["Zincir mağaza", "Restoran & Kafe", "Fırın & Pastane", "Kozmetik", "Marka & Franchise", "Otel", "Kurum & Dernek", "Açılış & Kampanya"],
  galeri=[("ornek5", "Kozmetik mağazası için poşet baskı tasarımı", "Tasarım Çalışması", 1), ("ornek6", "Restoran için poşet baskı tasarımı", "Tasarım Çalışması", 1), ("ornek7", "Pasta fırın için üç tasarım seçeneği", "3 Tasarım Seçeneği", 1), ("ornek1", "Baskısı tamamlanmış restoran poşeti", "Baskı Sonrası", 0)],
  sss=[("Logom yok, yine de baskılı poşet yaptırabilir miyim?", "Evet. İşletme adınızı ve poşette olmasını istediğiniz bilgileri iletin; size uygun bir çalışma hazırlayalım."),
       ("Hangi ürünlere baskı yapılıyor?", "Atlet ve mağaza poşetleri ile bez çantalar başta olmak üzere, ihtiyacınız olan ürün için baskı seçeneklerini WhatsApp'tan sorabilirsiniz.")]),
]

ILCELER = [
 dict(slug="yenisehir", ad="Yenişehir", ek="'de", ozet="Adresimizin bulunduğu ilçe; numune ve teslimatta kapı komşunuzuz.",
  p=["Umut Poşet Bez Çanta ve Ambalaj'ın adresi Yenişehir'de, <strong>Eğriçam Mahallesi 2270 Sokak No:2</strong>'de. İlçedeki işletmeler için bu, numuneyi görmek ve siparişi teslim almak açısından büyük kolaylık demek.",
     "Yenişehir; cadde mağazaları, alışveriş merkezleri çevresindeki butikleri, kafeleri, restoranları ve ofisleriyle Mersin'in en hareketli ticaret bölgelerinden biri. Mağaza poşetinden paket servis torbasına, bez çantadan kargo malzemesine kadar ihtiyaçlarınızı karşılıyoruz."],
  isletme=["Butik & Mağaza", "Kafe & Restoran", "Kozmetik", "Eczane", "Market", "E-ticaret"]),
 dict(slug="mezitli", ad="Mezitli", ek="'de", ozet="Sahil boyu kafe, restoran ve butiklere düzenli sevkiyat.",
  p=["Mezitli; sahil şeridindeki kafeleri, restoranları, pastaneleri ve cadde butikleriyle paket servis ve mağaza ambalajına en çok ihtiyaç duyulan ilçelerden biri. Yenişehir'deki adresimizden Mezitli'ye düzenli olarak sevkiyat yapıyoruz.",
     "Paket servis için kraft torba ve gıda ambalajı, mağazanız için logolu poşet ya da bez çanta; hangisine ihtiyacınız varsa numunesini görüp siparişinizi ücretsiz teslim alabilirsiniz."],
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
  p=["Tarsus; köklü çarşısı, şalgamcısından cezeryecisine kendine özgü esnafı ve canlı ticaretiyle Mersin'in en büyük ilçelerinden. Tarsus'taki işletmelere de baskılı ve baskısız poşet, bez çanta ve ambalaj ürünlerimizi ulaştırıyoruz.",
     "Yöresel ürün satan işletmeler için üzerinde marka adı bulunan poşet ve çantalar, ürünü Tarsus'tan başka şehirlere taşıyan birer tanıtım aracıdır. Teslimat günü için WhatsApp'tan bilgi alabilirsiniz."],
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
        s += f'<a class="mini-urun" href="{u["slug"]}.html"><figure class="gorsel"><img data-gorsel="{u["gorsel"]}" alt="" loading="lazy"></figure>{e(u["kisa"])}</a>'
    return s + "</div>"

# ------------------------------------------------------------------ ÜRÜN SAYFALARI
for u in URUNLER:
    sorular = u["sss"] + ORTAK_SSS
    mesaj = f'Merhaba, {u["kisa"]} hakkında bilgi ve fiyat almak istiyorum.'
    gal = ""
    if u["galeri"]:
        gal = '<h2>Üretimimizden örnekler</h2><div class="galeri">' + "".join(
            f'<figure class="gorsel{" tasarim" if t else ""}"><img data-gorsel="{k}" alt="{e(a)}" loading="lazy"><figcaption>{e(c)}</figcaption></figure>' for k, a, c, t in u["galeri"]) + "</div>"
    diger = [(x["kisa"], x["slug"] + ".html") for x in URUNLER if x is not u]
    govde = hero(kirinti(("Ürünler", "urunler.html"), (u["kisa"], "")), e(u["ad"]), u["giris"],
                 wa(mesaj, "WhatsApp'tan Teklif Al") + ara(), u["gorsel"], u["alt"], e(u["etiket"]))
    govde += f'''
<section class="bolum">
  <div class="kap icerik">
    <div class="yazi">
      <h2>{"Neden özel baskı?" if u["slug"].startswith("ozel") else e(u["kisa"]) + " neden önemli?"}</h2>
      <p>{u["p"][0]}</p>
      <p>{u["p"][1]}</p>
      <h2>{u.get("cesit_baslik", "Çeşitler ve seçenekler")}</h2>
      {tik(u["cesit"])}
      <h2>Kimler kullanıyor?</h2>
      <ul class="kullanim">{"".join(f"<li>{e(k)}</li>" for k in u["kullanim"])}</ul>
      {gal}
      <h2>Nasıl sipariş verilir?</h2>
      <p>WhatsApp'tan yazın ya da arayın; ihtiyacınız olan ürünü, ölçüyü ve yaklaşık adedi iletin. Mersin içindeyseniz numuneyi yerinde görün, teklifinizi alın ve siparişinizi adresinize ücretsiz teslim alın. Ayrıntılar için <a class="ic" href="numune-teslimat.html">Numune &amp; Teslimat</a> sayfasına bakabilirsiniz.</p>
      <h2>Sık sorulan sorular</h2>
      {sss(sorular)}
    </div>
    {yan(mesaj, "Diğer ürünler", diger)}
  </div>
</section>
''' + cta(f'{e(u["kisa"])} için teklif alın', "Ölçü ve adedi yazın, fiyatı hemen iletelim.", mesaj)
    sayfa(u["slug"] + ".html", u["title"], u["desc"], govde, sss_ld(sorular))

# ------------------------------------------------------------------ ÜRÜNLER
kartlar = "\n".join(KARTLAR)
govde = hero(kirinti(("Ürünler", "")), "Poşet, Bez Çanta ve Ambalaj Ürünlerimiz",
             "Baskılı ve baskısız poşetten bez çantaya, kargo malzemesinden gıda ambalajına kadar işletmenizin ihtiyacı olan ürün grupları. Ayrıntı için ürünü seçin ya da doğrudan WhatsApp'tan sorun.",
             wa("Merhaba, ürünleriniz hakkında bilgi ve fiyat almak istiyorum.", "WhatsApp'tan Teklif Al") + ara())
govde += f'''
<section class="bolum"><div class="kap"><div class="urunler">
{kartlar}
</div></div></section>
''' + cta("Aradığınız ürünü bulamadınız mı?", "Listede olmayan poşet ve ambalaj ürünleri için de bize yazın.", "Merhaba, sitenizde göremediğim bir ürün hakkında bilgi almak istiyorum: ")
sayfa("urunler.html", "Ürünler: Poşet, Bez Çanta ve Ambalaj Malzemeleri | Umut Ambalaj Mersin",
      "Mersin'de atlet ve mağaza poşeti, bez çanta, kargo poşeti, koli bandı, streç film, kraft torba, kese kâğıdı, balonlu naylon ve özel baskılı ambalaj.", govde)

# ------------------------------------------------------------------ İLÇE SAYFALARI
for il in ILCELER:
    ad = il["ad"]; yer = ad + il["ek"]
    mesaj = f"Merhaba, {ad} ilçesindeyim. Poşet / ambalaj ürünleriniz için bilgi ve fiyat almak istiyorum."
    sorular = [(f"{yer} teslimat ücretli mi?", f"Hayır. Mersin içi teslimatlarımız ücretsizdir; {ad} da buna dahildir. Teslim günü için WhatsApp'tan bilgi alabilirsiniz."),
               (f"{yer} numune görebilir miyim?", "Mersin içinde numune imkânımız var. İlgilendiğiniz ürünü yazın, numune için sizinle iletişime geçelim."),
               ORTAK_SSS[2]]
    diger = [(x["ad"] + " poşet ve ambalaj", x["slug"] + "-poset-ambalaj.html") for x in ILCELER if x is not il]
    govde = hero(kirinti(("Hizmet Bölgeleri", "hizmet-bolgeleri.html"), (ad, "")),
                 f"{yer} Baskılı Poşet, Bez Çanta ve Ambalaj", il["ozet"] + " Mersin içi numune imkânı ve ücretsiz teslimat.",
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
    sayfa(il["slug"] + "-poset-ambalaj.html", f"{ad} Poşet, Bez Çanta ve Ambalaj | Umut Ambalaj Mersin",
          f"{yer} baskılı ve baskısız poşet, bez çanta, kraft torba ve ambalaj malzemeleri. {ad} için numune imkânı ve ücretsiz teslimat. 0552 018 50 32", govde, sss_ld(sorular))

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
      "Yenişehir, Mezitli, Toroslar, Akdeniz, Tarsus, Erdemli, Silifke ve diğer Mersin ilçelerine poşet, bez çanta ve ambalaj sevkiyatı. Ücretsiz teslimat.", govde)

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
sayfa("numune-teslimat.html", "Numune ve Ücretsiz Teslimat | Umut Poşet Bez Çanta ve Ambalaj Mersin",
      "Mersin içinde poşet, bez çanta ve ambalaj ürünlerinde numune imkânı ve ücretsiz teslimat. Sipariş adımları ve sık sorulan sorular.", govde, sss_ld(ns))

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
        <h3>Umut Poşet Bez Çanta ve Ambalaj</h3>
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
      <div class="harita acik" style="margin-top:20px"><iframe title="Umut Poşet Bez Çanta ve Ambalaj konumu" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={HARITA_Q}&output=embed"></iframe></div>
    </div>
    {FORM}
  </div>
</section>
'''
sayfa("iletisim.html", "İletişim | Umut Poşet Bez Çanta ve Ambalaj, Yenişehir Mersin",
      "Umut Poşet Bez Çanta ve Ambalaj iletişim: 0552 018 50 32 (telefon ve WhatsApp), Eğriçam Mah. 2270 Sk. No:2 Yenişehir / Mersin. Yol tarifi ve hızlı teklif formu.", govde)

# ------------------------------------------------------------------ SITEMAP + ROBOTS
import glob
sayfalar = ["index.html"] + sorted(f for f in (os.path.basename(x) for x in glob.glob(os.path.join(KOK, "*.html"))) if f != "index.html")
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for f in sayfalar:
    sm += "  <url><loc>" + ALAN + ("" if f == "index.html" else f) + "</loc></url>\n"
open(os.path.join(KOK, "sitemap.xml"), "w", encoding="utf-8").write(sm + "</urlset>\n")
open(os.path.join(KOK, "robots.txt"), "w", encoding="utf-8").write("User-agent: *\nAllow: /\n\nSitemap: " + ALAN + "sitemap.xml\n")
print("yazıldı: sitemap.xml, robots.txt")
