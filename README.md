---

#  ShowMD - GitHub Style Live Previewer

**ShowMD**, yerel bilgisayarınızdaki Markdown (`.md`) dosyalarını GitHub arayüzü kalitesinde görüntülemenizi, yönetmenizi ve dışa aktarmanızı sağlayan hafif (lightweight) bir Python aracıdır.

## 🛠 Temel Özellikler

* **Canlı Önizleme (Hot-Reload):** Dosyada yaptığınız her değişiklik, tarayıcıda sayfa yenilemeye gerek kalmadan anında güncellenir.
* **GitHub Teması:** `github-markdown-css` kullanarak GitHub'ın orijinal karanlık mod (dark mode) stilini birebir yansıtır.
* **Dosya Yönetimi:** Terminal üzerinden yeni dosyalar oluşturabilir ve mevcut dosyalar arasında geçiş yapabilirsiniz.
* **HTML Dışa Aktarma (Export):** Markdown dosyalarınızı, CSS kodları içine gömülmüş (taşınabilir) tekil HTML dosyalarına dönüştürebilirsiniz.
* **Otomatik Başlatma:** Program çalıştığı anda varsayılan tarayıcınızı otomatik olarak açar.

## 📦 Kurulum

Programın çalışması için sisteminizde Python yüklü olmalıdır. Gerekli kütüphaneleri şu komutla kurabilirsiniz:

```bash
pip install flask markdown requests

```

## 🚀 Kullanım

Programı çalıştırmak için terminale şu komutu yazın:

```bash
# Mevcut klasörde çalıştır
python showmd.py

# Belirli bir klasörü izle
python showmd.py /dosya/yolu/notlarim

```

### Terminal Komutları

Program çalışırken terminale aşağıdaki harfleri yazarak komut verebilirsiniz:

| Komut | Açıklama |
| --- | --- |
| `n <isim>` | Yeni bir Markdown dosyası oluşturur (Örn: `n proje_notlari`) |
| `e` | Klasördeki tüm dosyaları `html_exports/` dizinine HTML olarak aktarır |
| `r` | Klasör içeriğini yeniden tarar |
| `q` | Programı güvenli bir şekilde kapatır |

## 📂 Dosya Yapısı

* **showmd.py:** Ana uygulama dosyası.
* **html_exports/:** Dışa aktarılan HTML dosyalarının bulunduğu otomatik oluşturulan klasör.
* **.md Dosyaları:** İzlenen ve düzenlenen dokümanlar.

## ⚙️ Teknik Detaylar

* **Backend:** Python Flask (Multi-threaded)
* **Rendering:** Python-Markdown (Extensions: `extra`, `codehilite`, `toc`, `nl2br`)
* **Frontend:** JavaScript (Async Polling for mtime check)
* **Styling:** GitHub Markdown CSS v5.2.0


---
