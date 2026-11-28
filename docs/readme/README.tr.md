<p align="center">
  <a href="../../README.md">English</a> · <a href="README.bg.md">Български</a> · <a href="README.pt-BR.md">Português (Brasil)</a> · <a href="README.cs.md">Čeština</a> · <a href="README.nl.md">Nederlands</a> · <a href="README.fr.md">Français</a> · <a href="README.fi.md">Suomi</a> · <a href="README.de.md">Deutsch</a> · <a href="README.el.md">Ελληνικά</a> · <a href="README.hu.md">Magyar</a> · <a href="README.it.md">Italiano</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.lo.md">ລາວ</a> · <a href="README.pl.md">Polski</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.es.md">Español</a> · <a href="README.zh-TW.md">繁體中文</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.ar.md">العربية</a> · <a href="README.uz.md">Özbekça</a>
</p>

<p align="center"><img src="../../assets/logo.svg" width="112" alt="Tascad logosu"></p>

<h1 align="center">Tascad</h1>

<p align="center">Rust ile geliştirilen, masaüstü ve web için açık kaynaklı 2B çizim ve 3B modelleme uygulaması.</p>

<p align="center">
  <a href="https://github.com/TASCAD_GITHUB_USER/Tascad/releases/latest"><img alt="Son sürüm" src="https://img.shields.io/github/v/release/TASCAD_GITHUB_USER/Tascad"></a>
  <a href="https://github.com/TASCAD_GITHUB_USER/Tascad/releases"><img alt="Sürüm indirmeleri" src="https://img.shields.io/github/downloads/TASCAD_GITHUB_USER/Tascad/total"></a>
  <a href="https://github.com/TASCAD_GITHUB_USER/Tascad/stargazers"><img alt="GitHub yıldızları" src="https://img.shields.io/github/stars/TASCAD_GITHUB_USER/Tascad"></a>
  <a href="../../LICENSE"><img alt="GPL-3.0 lisansı" src="https://img.shields.io/github/license/TASCAD_GITHUB_USER/Tascad"></a>
</p>

<p align="center">
  <a href="https://www.tascad.com"><strong>Web uygulamasını aç</strong></a> ·
  <a href="https://github.com/TASCAD_GITHUB_USER/Tascad/releases/latest"><strong>Masaüstü uygulamasını indir</strong></a> ·
  <a href="https://github.com/TASCAD_GITHUB_USER/Tascad/discussions"><strong>Tartışmalara katıl</strong></a>
</p>

<p align="center"><img src="../../site/workspace.png" alt="Tascad çalışma alanı" width="100%"></p>

## Genel bakış

Tascad; teknik çizim, pafta düzenleme ve katı modelleme için platformlar arası bir uygulamadır. DWG ve DXF çizimlerini doğrudan okur ve yazar; masaüstü ile tarayıcı sürümleri aynı düzenleme çekirdeğini paylaşır.

Proje aktif olarak geliştirilmektedir. Önemli üretim çizimlerinin yedeklerini saklayın ve tekrarlanabilir sorunları [GitHub Issues](https://github.com/TASCAD_GITHUB_USER/Tascad/issues) üzerinden bildirin.

## Öne çıkanlar

- **Doğrudan çizim iş akışı** — dönüştürme hizmeti olmadan DWG ve DXF dosyalarını açın, düzenleyin, kurtarın ve kaydedin.
- **Hassas 2B çizim** — çizgiler, çoklu çizgiler, eğriler, spline'lar, taramalar, nesne yakalama, izleme, katmanlar, bloklar ve dış referanslar.
- **Belgelendirme araçları** — metin, ölçülendirme, kılavuzlar, toleranslar, tablolar, model alanı, kağıt alanı, görünüm pencereleri ve çizim stilleri.
- **Çekirdek destekli 3B modelleme** — katı temel şekiller, ekstrüzyon, döndürme, süpürme, loft, Boolean işlemleri ve ACIS varlık mozaiklemesi.
- **GPU ile görüntüleme** — `wgpu` üzerinden hızlandırılmış 2B ve 3B görünüm pencereleri; ortografik ve perspektif kameralar.
- **Genişletilebilir iş akışları** — yerel eklentiler, komut betikleri, arayüzsüz dönüştürme ve satır tabanlı JSON otomasyon API'si.

<p align="center"><img src="../../site/modeling.png" alt="Tascad içinde 3B model" width="100%"></p>

## Dosya iş akışları

| Biçim veya iş akışı | Destek |
| --- | --- |
| DWG | Okuma ve yazma; R14 ile 2018 arasında sürümlü kaydetme hedefleri |
| DXF | Okuma ve yazma; R14 ile 2018 arasında sürümlü kaydetme hedefleri |
| BAK / SV$ | Çizim yedeklerini ve otomatik kayıt dosyalarını açma |
| OBJ | Çokgen ağlarını içe aktarma |
| LandXML | `CgPoint` ölçüm noktalarını içe aktarma |
| STL | 3B ağ verilerini dışa aktarma |
| STEP AP203 | 3B ağ verilerini dışa aktarma |
| PDF | Masaüstünde paftaları ve seçili geometrileri çizdirme |
| CSV | Varlık özellik verilerini çıkarma |
| CTB / STB | Çizim stili tablolarını yükleme ve düzenleme |

## Masaüstü mü, web mi?

Kurulum yapmadan hemen başlamak için [web uygulamasını](https://www.tascad.com) kullanın. Çizimler tarayıcı üzerinden seçilir ve yerel indirme olarak kaydedilir.

Yerel dosya ilişkilendirmeleri, dosya yöneticisi küçük resimleri, sistem yazdırması, PDF çıktısı, harici eklentiler, komut betikleri ve arayüzsüz otomasyon için masaüstü uygulamasını kullanın. Windows, Linux ve Apple Silicon macOS için sürüm derlemeleri sunulur.

## Kurulum

Güncel paketlerin tamamını [son sürümden](https://github.com/TASCAD_GITHUB_USER/Tascad/releases/latest) indirin.

### Windows

İmzalı x86-64 paketlerinden birini seçin:

- `Tascad-*-windows-x86_64-installer.msi` — Başlat menüsü kısayolları, DWG/DXF dosya ilişkilendirmeleri ve çizim küçük resimleri içeren önerilen kurucu.
- `Tascad-*-windows-x86_64-portable.exe` — kurulum gerektirmeyen bağımsız uygulama.

### Linux

x86-64 AppImage dosyasını indirin, çalıştırılabilir yapın ve başlatın:

```bash
chmod +x Tascad-*-linux-x86_64.AppImage
./Tascad-*-linux-x86_64.AppImage
```

### macOS

Yayımlanan macOS paketi Apple Silicon'ı destekler:

1. `Tascad-*-macos-arm64.dmg` dosyasını indirin.
2. Disk imajını açın ve `Tascad.app` uygulamasını **Applications** klasörüne sürükleyin.
3. Gatekeeper ilk çalıştırmayı engellerse uygulamayı **System Settings → Privacy & Security** bölümünden onaylayın.

Uygulama geçici imzaya sahiptir ancak şu anda Apple tarafından noterlenmemiştir.

## Diller

Tascad sistem dilini izleyebilir veya şu 23 arayüz dilinden birini kullanabilir:

> Arapça · Brezilya Portekizcesi · Bulgarca · Çekçe · Felemenkçe · İngilizce · Fince · Fransızca · Almanca · Yunanca · Hintçe · Macarca · İtalyanca · Japonca · Korece · Laoca · Lehçe · Rusça · Basitleştirilmiş Çince · İspanyolca · Geleneksel Çince · Türkçe · Vietnamca

Dili uygulama ayarlarından değiştirin. **Sistem** seçildiğinde tarayıcı sürümü de tarayıcının tercih ettiği yerel ayarı kullanır.

## Kaynaktan derleme

### Masaüstü

Gereksinimler:

- Git
- Güncel kararlı Rust araç zinciri
- Platforma ait grafik ve yazı tipi geliştirme kitaplıkları

Ubuntu veya Debian'da yerel bağımlılıkları yükleyin:

```bash
sudo apt update
sudo apt install libgl1-mesa-dev libx11-dev libxcursor-dev libxi-dev \
  libxrandr-dev libxkbcommon-dev libwayland-dev libfontconfig1-dev \
  libfreetype6-dev
```

Ardından derleyin:

```bash
git clone https://github.com/TASCAD_GITHUB_USER/Tascad.git
cd Tascad
cargo build --release --bin Tascad
```

Oluşturulan ikili dosya `target/release/Tascad` konumuna yazılır (Windows'ta `Tascad.exe`).

### Web

WebAssembly hedefini ve derleme araçlarını bir kez yükleyin:

```bash
rustup target add wasm32-unknown-unknown
cargo install trunk wasm-bindgen-cli
```

Geliştirme sunucusunu başlatın:

```bash
trunk serve
```

## Otomasyon

Masaüstü ikili dosyası tek seferlik dönüştürmeyi ve kalıcı arayüzsüz sunucuyu destekler:

```bash
Tascad --export input.dwg output.dxf
Tascad --serve
Tascad --serve --port 4242
Tascad --mcp
```

Sunucu standart giriş/çıkış veya yerel TCP soketi üzerinden satır başına bir JSON nesnesi alışverişi yapar. [Otomasyon kılavuzuna](../automation/README.md) bakın.

## Eklentiler

Masaüstü eklentileri ayrı işlemlerde çalışır ve sürümlü eklenti API'si üzerinden ana uygulamayla iletişim kurar. Tarayıcı derlemesi yerel eklentileri yüklemez.

- [Eklenti mimarisi](../plugin-architecture.md)
- [Eklenti şablonu](../plugin-template/README.md)
- [Eklenti kayıt defteri](../../plugins/README.md)

## Proje belgeleri

- [Otomasyon API'si](../automation/README.md)
- [Eklenti mimarisi](../plugin-architecture.md)
- [Mozaikleme işlem hattı](../tessellation.md)
- [Güvenlik politikası](../../SECURITY.md)

## Katkıda bulunma

Hata bildirimleri, odaklı pull request'ler, çeviriler, belge iyileştirmeleri ve eklenti katkıları kabul edilir.

- Yeni bildirim açmadan önce mevcut [issue'larda](https://github.com/TASCAD_GITHUB_USER/Tascad/issues) arama yapın.
- Sorular ve fikirler için [Discussions](https://github.com/TASCAD_GITHUB_USER/Tascad/discussions) bölümünü kullanın.
- Güvenlik açıklarını [güvenlik politikasını](../../SECURITY.md) izleyerek özel olarak bildirin.

## Proje büyümesi

<a href="https://github.com/TASCAD_GITHUB_USER/Tascad/stargazers">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://www.tascad.com/star-history-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://www.tascad.com/star-history-light.svg">
    <img alt="Tascad yıldızları ve sürüm indirmeleri" src="https://www.tascad.com/star-history-light.svg">
  </picture>
</a>

## Projeyi destekleyin

Tascad işinize yardımcı oluyorsa geliştirmeyi [GitHub Sponsors](https://github.com/sponsors/TASCAD_GITHUB_USER) veya [Patreon](https://www.patreon.com/TASCAD_GITHUB_USER) üzerinden destekleyin.

## Lisans

Tascad, [GNU Genel Kamu Lisansı v3.0](../../LICENSE) kapsamında dağıtılır.
