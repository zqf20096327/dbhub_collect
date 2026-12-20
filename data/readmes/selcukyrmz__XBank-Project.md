<div align="center">

# X Bank

**C# Windows Forms ve MySQL ile geliştirilmiş ATM / bankacılık simülasyonu**

![.NET Framework](https://img.shields.io/badge/.NET%20Framework-4.7.2-512BD4?style=flat-square)
![C#](https://img.shields.io/badge/C%23-WinForms-239120?style=flat-square)
![MySQL](https://img.shields.io/badge/MySQL-8%2B-4479A1?style=flat-square&logo=mysql&logoColor=white)
![Lisans](https://img.shields.io/badge/Lisans-Source--Available-orange?style=flat-square)

[Özellikler](#özellikler) &nbsp;|&nbsp; [Ekran Görüntüleri](#ekran-görüntüleri) &nbsp;|&nbsp; [Mimari](#mimari) &nbsp;|&nbsp; [Kurulum](#kurulum) &nbsp;|&nbsp; [Lisans](#lisans)

<br>

<img src="screenshots/giris.png" alt="X Bank giriş ekranı" width="85%">

</div>

<br>

> Bu proje eğitim amaçlı bir simülasyondur. Gerçek bir bankacılık sistemi değildir; gerçek para veya kişisel veriyle kullanılmamalıdır.

## Özellikler

| Özellik | Açıklama |
| --- | --- |
| **Giriş** | TC Kimlik No ve şifre ile giriş. Üç hatalı denemede uygulama kapanır. |
| **Kayıt** | TC Kimlik No algoritmasıyla doğrulama, şifre kuralı (8–64 karakter; büyük harf, küçük harf ve rakam), otomatik hesap numarası ve IBAN üretimi. |
| **Şifre yenileme** | TC Kimlik No ve ad soyad eşleşmesi gerekir. Eski şifre yeniden kullanılamaz; iki yenileme arasında 24 saat beklenir. |
| **Para çekme / yatırma** | Bakiye kontrolü ve işlem başına 1.000.000.000 TL üst limit. |
| **Havale** | IBAN veya hesap numarası ile gönderim. Gönderen ve alıcı hesapta ayrı işlem kaydı oluşur. |
| **Hesap özeti** | Son işlemlerin listesi, gelir ve gider renkleri, maskelenmiş IBAN gösterimi. |

## Ekran Görüntüleri

<table>
  <tr>
    <td align="center"><b>Ana panel</b><br><img src="screenshots/ana-panel.png" width="400"></td>
    <td align="center"><b>Hesap özeti</b><br><img src="screenshots/hesap-ozeti.png" width="400"></td>
  </tr>
  <tr>
    <td align="center"><b>Hesap oluşturma</b><br><img src="screenshots/hesap-olustur.png" width="400"></td>
    <td align="center"><b>Şifre yenileme</b><br><img src="screenshots/sifremi-unuttum.png" width="400"></td>
  </tr>
</table>

## Mimari

Uygulama üç katmandan oluşur: Windows Forms arayüzü, iş mantığını içeren sınıf kitaplığı ve MySQL veritabanı.

```mermaid
flowchart LR
    A["BankProject<br/>Windows Forms arayüzü"] --> B["xbank.dll<br/>İş mantığı"]
    B --> C[("MySQL<br/>xbank")]
```

```mermaid
erDiagram
    Musteriler ||--o{ Hesaplar : "sahip"
    Hesaplar   ||--o{ Islemler : "hareket"
    Musteriler { int musteriID PK  char TC  string adsoyad  string sifre }
    Hesaplar   { int hesapID PK  string hesapNo  string IBAN  decimal bakiye }
    Islemler   { int islemID PK  enum islemTuru  decimal tutar  datetime tarih }
```

### Güvenlik ve veri bütünlüğü

- Şifreler düz metin saklanmaz; rastgele tuz ile **PBKDF2** (10.000 iterasyon) kullanılarak hashlenir.
- Tüm SQL sorguları parametrelidir.
- Para hareketleri veritabanı transaction'ı içinde yürütülür; işlem ya tamamen gerçekleşir ya da hiç gerçekleşmez.
- Veritabanı kısıtları: bakiye sıfırdan küçük olamaz, işlem tutarı sıfırdan büyük olmalıdır, TC Kimlik No 11 haneli olmalıdır.

## Kurulum

**Gereksinimler:** Windows, Visual Studio 2022 veya üzeri (.NET Framework 4.7.2), MySQL 8+ veya MariaDB 10.5+ (örneğin XAMPP).

**1. Projeyi indirin**

```bash
git clone https://github.com/selcukyrmz/XBank-Project.git
```

**2. Veritabanını oluşturun**

```bash
mysql -u root -p < xbank_database.sql
```

Betik, mevcut `xbank` tablolarını silip yeniden oluşturur ve örnek verileri ekler. phpMyAdmin kullanıyorsanız dosyayı *İçe Aktar* bölümünden yükleyebilirsiniz.

**3. Bağlantıyı yapılandırın**

`xbank.dll/DBbaglanti.cs` dosyasındaki bağlantı bilgisini kendi sunucunuza göre düzenleyin.

**4. Çalıştırın**

`BankProject.slnx` dosyasını Visual Studio'da açın, NuGet paketlerini geri yükleyin ve **BankProject** projesini başlangıç projesi olarak çalıştırın.

<details>
<summary><b>Demo hesaplar</b></summary>

<br>

Tüm örnek müşterilerin şifresi `Demo1234` değeridir.

| Ad Soyad | TC Kimlik No |
| --- | --- |
| Ayşe Yılmaz | 24891536738 |
| Mehmet Demir | 37159482616 |
| Zeynep Kaya | 49263817550 |
| Caner Öztürk | 51847293650 |
| Elif Şahin | 63928174550 |

Tüm ad, TC Kimlik No, IBAN ve tutarlar uydurmadır.

</details>

<details>
<summary><b>Sorun giderme: görseller veya arka planlar görünmüyor</b></summary>

<br>

Projeyi ZIP olarak indirdiyseniz Windows dosyaları internetten indirilmiş olarak işaretler ve Visual Studio `.resx` dosyalarındaki görselleri yükleyemez. ZIP dosyasını çıkarmadan önce PowerShell'de engeli kaldırın:

```powershell
Unblock-File -Path "$env:USERPROFILE\Downloads\XBank-Project-main.zip"
```

ZIP dosyasını zaten çıkardıysanız:

```powershell
Get-ChildItem -Path "C:\Yol\XBank-Project" -Recurse | Unblock-File
```

`git clone` ile indirildiğinde bu sorun oluşmaz.

</details>

## Yol Haritası

- [ ] Bağlantı bilgisinin ortam değişkeni veya yapılandırma dosyasından okunması
- [ ] Hesap kilitleme (üç deneme sınırı şu an yalnızca arayüzde uygulanmaktadır)
- [ ] Birden fazla hesap ve döviz desteği
- [ ] Birim testleri

## Lisans

Bu proje **Source-Available (Yalnızca Değerlendirme)** lisansı ile paylaşılmıştır. Kodu inceleyebilir, fork'layabilir ve kendi bilgisayarınızda kişisel, ticari olmayan amaçla çalıştırabilirsiniz. İzinsiz yeniden yayınlama, ticari kullanım ve gerçek verilerle kullanım yasaktır. Ayrıntılar için [LICENSE](LICENSE) dosyasına bakın.

İzin talepleri: [selcukyrmz@gmail.com](mailto:selcukyrmz@gmail.com)

<div align="center">

<sub>Copyright © 2026 Selçuk Yörümez</sub>

</div>
