/* =====================================================================
   AYARLAR — Görselleri ve iletişim numarasını buradan değiştirebilirsiniz
   ---------------------------------------------------------------------
   Görsel değiştirmek için ilgili satırdaki adresi kendi görselinizin
   adresiyle değiştirin. Kendi fotoğrafınızı kullanmak için dosyayı bu
   klasördeki "gorseller" klasörüne atıp örn. "gorseller/poset.jpg" yazın.
   Bir görsel yüklenemezse yerinde sarı-koyu desenli yer tutucu görünür.
   ===================================================================== */
var AYAR = {
  whatsapp: "905520185032",
  // Google Ads dönüşümü: WhatsApp, telefon ve teklif formu tıklamalarında gönderilir
  donusum: "AW-18636491615/mHHbCN37vs4dEN-WybZF",
  gorseller: {
    hero1:    "gorseller/baskili-poset-damak.jpg", // kendi üretimimiz: baskılı atlet poşet
    hero2:    "gorseller/baskisiz-beyaz-poset.jpg", // kendi ürünümüz: beyaz atlet poşet
    hero3:    "gorseller/baskili-poset-mutfak-namu.jpg", // kendi üretimimiz: baskılı atlet poşet
    hero4:    "gorseller/baskili-poset-kuruyemis.jpg", // kendi üretimimiz: kuruyemişçi poşeti
    poset:    "gorseller/baskisiz-beyaz-poset.jpg", // kendi ürünümüz: baskısız beyaz atlet poşet
    kargo:    "https://images.unsplash.com/photo-1617909518330-40f3712c516c", // bantlı kargo kolisi
    kraft:    "https://images.unsplash.com/photo-1597974828431-9078248d8cc9", // paket servis kutu ve kapları
    balonlu:  "https://images.unsplash.com/photo-1736979110904-d9d9efb35cf6", // balonlu naylon
    kurumsal: "gorseller/baskili-poset-koliler.jpg", // kendi üretimimiz: paketlenmiş baskılı poşetler
    bolge:    "gorseller/baskili-poset-koliler.jpg", // kendi üretimimiz: teslimata hazır paketler
    // "Üretimimizden Örnekler" galerisi
    ornek1:   "gorseller/baskili-poset-mutfak-namu.jpg",
    ornek2:   "gorseller/baskili-poset-damak.jpg",
    ornek3:   "gorseller/baskili-poset-kuruyemis.jpg",
    ornek4:   "gorseller/baskili-poset-koliler.jpg",
    ornek5:   "gorseller/tasarim-kozmetik.jpg",
    ornek6:   "gorseller/tasarim-mutfak-namu.jpg",
    ornek7:   "gorseller/tasarim-pasta-firin.jpg",
    ornek8:   "gorseller/baskisiz-siyah-poset.jpg"
  }
};

(function () {
  // Görselleri yerleştir
  document.querySelectorAll("img[data-gorsel]").forEach(function (img) {
    var adres = AYAR.gorseller[img.dataset.gorsel];
    if (!adres) { img.remove(); return; }
    img.onerror = function () { img.remove(); };
    if (adres.indexOf("images.unsplash.com") > -1 && adres.indexOf("?") === -1) {
      adres += "?auto=format&fit=crop&w=900&q=75";
    }
    img.src = adres;
  });

  // WhatsApp bağlantıları (ürüne özel hazır mesaj)
  function waLink(mesaj) {
    return "https://wa.me/" + AYAR.whatsapp + "?text=" + encodeURIComponent(mesaj);
  }
  document.querySelectorAll("a[data-wa]").forEach(function (a) {
    a.href = waLink(a.dataset.wa);
  });

  // Google Ads dönüşümü: WhatsApp ve telefon bağlantılarına tıklanınca gönder
  function donusumGonder() {
    if (!AYAR.donusum || typeof window.gtag !== "function") return;
    window.gtag("event", "conversion", { send_to: AYAR.donusum, value: 1.0, currency: "TRY" });
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest ? e.target.closest("a[href]") : null;
    if (!a) return;
    var h = a.getAttribute("href") || "";
    if (h.indexOf("tel:") === 0 || h.indexOf("https://wa.me/") === 0) donusumGonder();
  }, true);

  // Mobil menü
  var dugme = document.getElementById("menuDugme");
  var menu = document.getElementById("menu");
  dugme.addEventListener("click", function () {
    var acik = menu.classList.toggle("acik");
    dugme.setAttribute("aria-expanded", acik);
  });
  menu.addEventListener("click", function (e) {
    if (e.target.tagName === "A") { menu.classList.remove("acik"); dugme.setAttribute("aria-expanded", "false"); }
  });

  // Mega menü (Tüm Ürünler): tıklayınca aç/kapat, dışarı tıklayınca kapat
  var mega = document.getElementById("mega"), megaDugme = document.getElementById("megaDugme");
  if (mega && megaDugme) {
    megaDugme.addEventListener("click", function () {
      var acik = mega.classList.toggle("acik");
      megaDugme.setAttribute("aria-expanded", acik);
    });
    document.addEventListener("click", function (e) {
      if (!mega.contains(e.target)) { mega.classList.remove("acik"); megaDugme.setAttribute("aria-expanded", "false"); }
    });
  }

  // Mobilde aşağı kaydırınca arama satırını gizle (üst menü yer kaplamasın)
  window.addEventListener("scroll", function () {
    document.body.classList.toggle("kaydi", window.scrollY > 140);
  }, { passive: true });

  // Ürün arama kutusu
  var aramaForm = document.getElementById("aramaForm"), aramaGir = document.getElementById("aramaGir"), aramaSonuc = document.getElementById("aramaSonuc");
  function sade(t) {
    return t.toLocaleLowerCase("tr").replace(/ı/g, "i").replace(/ş/g, "s").replace(/ç/g, "c").replace(/ğ/g, "g").replace(/ö/g, "o").replace(/ü/g, "u").replace(/â/g, "a");
  }
  function aramaYap() {
    var q = sade(aramaGir.value.trim()), veri = window.URUN_VERI || [];
    if (!q) { aramaSonuc.hidden = true; aramaGir.setAttribute("aria-expanded", "false"); return []; }
    var kelimeler = q.split(/\s+/);
    var bulunan = veri.filter(function (u) { var h = sade(u.ara); return kelimeler.every(function (k) { return h.indexOf(k) > -1; }); }).slice(0, 8);
    aramaSonuc.innerHTML = "";
    if (!bulunan.length) {
      var li = document.createElement("li"); li.className = "bos";
      li.textContent = "Sonuç bulunamadı. WhatsApp'tan sorabilirsiniz.";
      aramaSonuc.appendChild(li);
    }
    bulunan.forEach(function (u) {
      var li = document.createElement("li"), a = document.createElement("a"), k = document.createElement("small");
      a.href = u.url; a.textContent = u.ad; k.textContent = u.kat; a.appendChild(k); li.appendChild(a); aramaSonuc.appendChild(li);
    });
    aramaSonuc.hidden = false; aramaGir.setAttribute("aria-expanded", "true");
    return bulunan;
  }
  if (aramaForm) {
    aramaGir.addEventListener("input", aramaYap);
    aramaGir.addEventListener("focus", aramaYap);
    aramaForm.addEventListener("submit", function (e) {
      e.preventDefault();
      var b = aramaYap();
      if (b.length) location.href = b[0].url;
    });
    document.addEventListener("click", function (e) { if (!aramaForm.contains(e.target)) aramaSonuc.hidden = true; });
    aramaGir.addEventListener("keydown", function (e) { if (e.key === "Escape") { aramaSonuc.hidden = true; aramaGir.blur(); } });
  }

  // Kayan vitrin (hero slider): 4,5 sn'de bir, oklar, noktalar, klavye ve dokunmatik kaydırma
  var slaytKutu = document.getElementById("slaytlar");
  if (slaytKutu) {
    var slaytlar = slaytKutu.querySelectorAll(".slayt"), nokta = document.getElementById("slaytNokta"), simdiki = 0, zamanlayici = null;
    var azHareket = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    function git(n) {
      simdiki = (n + slaytlar.length) % slaytlar.length;
      slaytlar.forEach(function (s, i) { s.classList.toggle("aktif", i === simdiki); s.setAttribute("aria-hidden", i !== simdiki); });
      nokta.querySelectorAll("button").forEach(function (b, i) { b.setAttribute("aria-current", i === simdiki); });
    }
    function baslat() { if (azHareket) return; durdur(); zamanlayici = setInterval(function () { git(simdiki + 1); }, 4500); }
    function durdur() { if (zamanlayici) clearInterval(zamanlayici); zamanlayici = null; }
    slaytlar.forEach(function (_, i) {
      var b = document.createElement("button"); b.type = "button"; b.setAttribute("aria-label", (i + 1) + ". slayt");
      b.addEventListener("click", function () { git(i); baslat(); }); nokta.appendChild(b);
    });
    document.getElementById("slaytOnceki").addEventListener("click", function () { git(simdiki - 1); baslat(); });
    document.getElementById("slaytSonraki").addEventListener("click", function () { git(simdiki + 1); baslat(); });
    var slider = slaytKutu.parentNode, x0 = null, y0 = null;
    slider.addEventListener("mouseenter", durdur); slider.addEventListener("mouseleave", baslat);
    slider.addEventListener("focusin", durdur); slider.addEventListener("focusout", baslat);
    slider.addEventListener("touchstart", function (e) { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; durdur(); }, { passive: true });
    slider.addEventListener("touchend", function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
      if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) git(simdiki + (dx < 0 ? 1 : -1));
      x0 = null; baslat();
    }, { passive: true });
    slider.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") { git(simdiki - 1); baslat(); }
      if (e.key === "ArrowRight") { git(simdiki + 1); baslat(); }
    });
    document.addEventListener("visibilitychange", function () { document.hidden ? durdur() : baslat(); });
    git(0); baslat();
  }

  // Ürün vitrini sekmeleri (filtre)
  var vitrin = document.getElementById("vitrin");
  if (vitrin) {
    var sekmeler = document.querySelectorAll(".sekmeler button");
    sekmeler.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var f = btn.dataset.filtre;
        sekmeler.forEach(function (b) { b.setAttribute("aria-selected", b === btn); });
        vitrin.querySelectorAll(".urun").forEach(function (u) {
          u.hidden = (" " + u.dataset.sek + " ").indexOf(" " + f + " ") === -1;
        });
      });
    });
  }

  // Hızlı teklif formu -> WhatsApp
  var form = document.getElementById("teklifForm");
  var formNot = document.getElementById("formNot");
  if (form) form.addEventListener("submit", function (e) {
    e.preventDefault();
    var v = function (id) { return document.getElementById(id).value.trim(); };
    var ad = v("fAd"), urun = v("fUrun");
    if (!ad || !urun) {
      formNot.textContent = "Lütfen ad soyad ve ilgilendiğiniz ürünü doldurun.";
      formNot.style.color = "#DC2626";
      document.getElementById(!ad ? "fAd" : "fUrun").focus();
      return;
    }
    var satirlar = ["Merhaba, web sitenizden fiyat / numune talebi gönderiyorum.", ""];
    if (v("fIsletme")) satirlar.push("İşletme: " + v("fIsletme"));
    satirlar.push("Yetkili: " + ad);
    satirlar.push("İlgilenilen ürün: " + urun);
    if (v("fIlce")) satirlar.push("İlçe / Adres: " + v("fIlce"));
    if (v("fNot")) satirlar.push("Not: " + v("fNot"));
    formNot.textContent = "WhatsApp açılıyor… Mesajı gönder tuşuna basmanız yeterli.";
    formNot.style.color = "#16A34A";
    donusumGonder();
    window.open(waLink(satirlar.join("\n")), "_blank", "noopener");
  });

  // Menüde bulunulan sayfayı işaretle
  var sayfa = location.pathname.split("/").pop() || "index.html";
  document.querySelectorAll(".katbar > .kap > a").forEach(function (a) {
    if (a.getAttribute("href") === sayfa) a.setAttribute("aria-current", "page");
  });

  document.getElementById("yil").textContent = new Date().getFullYear();
})();
