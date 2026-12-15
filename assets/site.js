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
  gorseller: {
    hero1:    "gorseller/baskili-poset-damak.jpg", // kendi üretimimiz: baskılı atlet poşet
    hero2:    "https://images.unsplash.com/photo-1544816155-12df9643f363", // bej bez çanta
    hero3:    "https://images.unsplash.com/photo-1617909517433-b38d5b21629b", // sarı zeminde karton koliler
    hero4:    "gorseller/baskili-poset-kuruyemis.jpg", // kendi üretimimiz: kuruyemişçi poşeti
    poset:    "gorseller/baskisiz-beyaz-poset.jpg", // kendi ürünümüz: baskısız beyaz atlet poşet
    bezcanta: "https://images.unsplash.com/photo-1574365569389-a10d488ca3fb", // beyaz bez çanta
    kargo:    "https://images.unsplash.com/photo-1617909518330-40f3712c516c", // bantlı kargo kolisi
    kraft:    "https://images.unsplash.com/photo-1597974828431-9078248d8cc9", // paket servis kutu ve kapları
    balonlu:  "https://images.unsplash.com/photo-1736979110904-d9d9efb35cf6", // balonlu naylon
    kurumsal: "gorseller/baskili-poset-koliler.jpg", // kendi üretimimiz: paketlenmiş baskılı poşetler
    bolge:    "https://images.unsplash.com/photo-1769355104335-acef3aa4c9b6", // depoda koliler ve ambalaj malzemeleri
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
    window.open(waLink(satirlar.join("\n")), "_blank", "noopener");
  });

  // Menüde bulunulan sayfayı işaretle
  var sayfa = location.pathname.split("/").pop() || "index.html";
  document.querySelectorAll(".menu a").forEach(function (a) {
    if (a.getAttribute("href") === sayfa) a.setAttribute("aria-current", "page");
  });

  document.getElementById("yil").textContent = new Date().getFullYear();
})();
