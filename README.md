# Umut Poşet Bez Çanta ve Ambalaj — Web Sitesi

Statik site; kurulum gerektirmez. GitHub Pages, Netlify, Vercel ya da herhangi bir hosting'e doğrudan yüklenebilir.

## Sayfalar

- `index.html` — ana sayfa (tüm bölümler)
- `urunler.html` + 6 ürün sayfası (`atlet-magaza-posetleri.html`, `bez-canta.html`, …)
- `hizmet-bolgeleri.html` + 7 ilçe sayfası (`yenisehir-poset-ambalaj.html`, …)
- `numune-teslimat.html`, `iletisim.html`

## Düzenleme

- **Ana sayfa:** doğrudan `index.html`.
- **İç sayfalar:** `tools/build.py` içindeki `URUNLER` / `ILCELER` listelerini düzenleyip depo kökünde `python3 tools/build.py` çalıştırın. Üst menü, footer ve ikonlar `index.html`'den alınır; menüyü değiştirdiyseniz de aynı komutu çalıştırın.
- **Görseller:** `assets/site.js` başındaki `AYAR.gorseller` listesi; her görsel tek satır. Kendi fotoğraflarınız `gorseller/` klasöründe.
- **WhatsApp numarası:** `assets/site.js` içindeki `AYAR.whatsapp`. Telefon için dosyalarda `+905520185032` ve `0552 018 50 32` ifadelerini arayın.
- **Tasarım:** `assets/site.css`.
