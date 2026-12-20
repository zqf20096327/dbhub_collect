# SalesPulse

**Yüksek hacimli e-ticaret yönetimi ve satış analitiği**

[English](README.en.md) · [Türkçe](README.md)

`C#` · `.NET 8` · `ASP.NET Core MVC` · `Dapper` · `SQL Server 2022` · `T-SQL`

SalesPulse, Türkiye genelinde satış yapan bir e-ticaret operasyonunun yönetim panelidir. Sipariş, ürün ve kategori yönetimi ile satış analitiğini tek uygulamada bir araya getirir. Sentetik veri seti üzerinden yüksek hacimli veri erişimi ve SQL Server sorgu optimizasyonu yaklaşımlarını gösterir.

Sipariş, ürün ve kategori verileri `DapperProjectDb` veritabanında saklanır. Uygulama `DapperDbContext`, `SqlConnection` ve parametreli Dapper sorgularını kullanır. Filtreleme, sıralama, sayfalama ve rapor toplamları veritabanında çalışır.

| Sentetik sipariş | Sipariş kalemi | Müşteri | Ürün |
| ---: | ---: | ---: | ---: |
| 2.000.000 | 3.500.000 | 100.000 | 5.000 |

![Gösterge paneli](docs/screenshots/gosterge-paneli.png)

## İçindekiler

- [Temel özellikler](#temel-özellikler)
- [Performans ölçümleri](#performans-ölçümleri)
- [Mimari ve proje yapısı](#mimari-ve-proje-yapısı)
- [Veritabanı tasarımı](#veritabanı-tasarımı)
- [Uygulama ekranları](#uygulama-ekranları)
- [Kurulum](#kurulum)

## Temel özellikler

| Modül | Özellikler |
| --- | --- |
| Gösterge paneli | Toplam sipariş, ciro, müşteri, ortalama sepet, aylık eğilim, ilk 10 kategori ve şehir, durum dağılımı, adet ve ciroya göre ilk 10 ürün |
| Sipariş yönetimi | Sipariş no, müşteri, şehir, tarih, tutar, ödeme ve durum; arama, tarih/şehir/durum/tutar filtreleri, kolon sıralama, sunucu taraflı sayfalama, detay penceresi ve en fazla 10.000 satırlık CSV aktarımı |
| Satış analizi | En yüksek cirolu 20 müşteri, şehir sıralaması, kategorilerin aylık performansı, en yüksek gelirli ürünler, tekrar alışveriş oranı ve eşit uzunluktaki önceki dönemle karşılaştırma |
| Ürün ve kategori yönetimi | Aynı SQL Server veritabanını kullanan katalog listeleme, oluşturma ve güncelleme ekranları |

**Raporlama kuralları:** Ciro, ortalama sepet, kategori, şehir, ürün ve tekrar alışveriş oranı iptal edilen siparişleri içermez. Toplam sipariş ve durum dağılımı tüm kayıtları sayar.

## Performans ölçümleri

Repository'de belgelenen ölçümler SQL Server 2022 Express üzerinde yaklaşık 12 aylık veri aralığında gerçekleştirilmiştir. Ekran süreleri tam tarayıcı yanıt süresini değil, ilgili veritabanı sorgularını ifade eder.

### SQL indeksleri öncesi ve sonrası

| Sorgu | Önce | Sonra | Önce mantıksal okuma | Sonra mantıksal okuma |
| --- | ---: | ---: | ---: | ---: |
| Sipariş sayfası, İstanbul + tamamlandı, OFFSET/FETCH | 432 ms | 1 ms | 20.469 | 180 |
| Aylık satış eğilimi, GROUP BY | 964 ms | 388 ms | 20.161 | 7.178 |
| En yüksek cirolu müşteriler, JOIN / GROUP BY / HAVING | 1.020 ms | 539 ms | 20.586 | 7.262 |

Karşılaştırılan sorgular; İstanbul ve tamamlanmış siparişler için tarih aralıklı sayfalama, aylık ciro ve sipariş sayısı ile en az iki siparişi bulunan müşterilerin cirosudur. Sonuçlar sentetik veriyle yapılan belirli sorgu ölçümlerine aittir; uygulama genelinde aynı hızlanmayı garanti etmez.

Ölçüm koşulları ve ayrıntıları: [database/performance-results.md](database/performance-results.md).

### Ekran bazlı veritabanı sorgu süreleri

| Ekran | Süre |
| --- | ---: |
| Gösterge paneli, 12 ay | 1,7 sn |
| Gösterge paneli, 30 gün | 0,5 sn |
| Sipariş listesi, sayfa 2 | 1,5 sn |
| Sipariş no araması (`SP01261475`) | 21 ms |
| Satış analizi, 12 ay (plan hazırken) | 2,8 sn |

İlk satış analizi isteği plan derlemesi nedeniyle yaklaşık 10 saniye sürebilir. Sonraki istekler belgelenen koşullarda yukarıdaki sürelere iner.

### İndeks stratejisi

| İndeks | Karşıladığı ihtiyaç |
| --- | --- |
| `IX_Orders_OrderDate_Status` | Tarih aralığı, aylık eğilim, durum |
| `IX_Orders_City_OrderDate` | Şehir ve tarih filtresi |
| `IX_Orders_Customer_OrderDate` | Müşteri cirosu ve tekrar oranı |
| `IX_Orders_Pending` | Üst çubuktaki bekleyen siparişler |
| `IX_Customers_FullName` | Müşteri adı araması |
| `IX_OrderDetails_OrderId` | Sipariş detayı |
| `IX_OrderDetails_ProductId` | Ürün cirosu |
| `IX_Payments_OrderId_Cover` | Ödeme yöntemi |
| `NCCI_Orders_Analytics` | Sipariş toplamları |
| `NCCI_OrderDetails_Analytics` | Kalem toplamları |

İndeks tanımları: [03_indexes.sql](database/03_indexes.sql).

## Mimari ve proje yapısı

Web uygulamasında sunum, servis ve veri erişim sorumlulukları aynı ASP.NET Core MVC projesi içerisinde ayrılmıştır. Veri üreticisi ayrı bir konsol uygulamasıdır; API değildir.

```mermaid
flowchart TD
    A[ASP.NET Core MVC / Admin Areas] --> B[Dashboard / Orders / Sales / Katalog servisleri]
    B --> C[DapperDbContext / SqlConnection]
    C --> D[(SQL Server / DapperProjectDb)]
    E[SalesPulse.DataGen konsol] --> F[(SalesPulseDb)]
    F -->|SQL kopyalama betiği| D
```

| Dizin / dosya | Sorumluluk |
| --- | --- |
| `DapperApp.Web/Context/DapperDbContext.cs` | `SqlConnection` oluşturma |
| `DapperApp.Web/Services/Products`, `Services/Categories` | Ürün ve kategori kataloğu |
| `DapperApp.Web/Services/Dashboard`, `Services/Orders`, `Services/Sales` | Aynı Dapper yaklaşımıyla raporlama ve analiz |
| `DapperApp.Web/Areas/Admin` | Yönetim sayfaları |
| `database/01_schema.sql` | Satış şeması |
| `database/02_stored_procedures.sql` | Saklı yordamlar |
| `database/03_indexes.sql` | Rowstore ve columnstore indeksleri |
| `database/05_copy_into_dapperproject.sql` | Üretilen veriyi `DapperProjectDb` içine aktarır |
| `SalesPulse.DataGen` | Tek seferlik toplu veri üretimi için konsol uygulaması |

Panel sorguları `string` SQL ve `DynamicParameters` ile yazılır. Sıralama kolonları izin verilen değerler listesiyle sınırlandırılır. Arama bir `SP` sipariş numarasıyla eşleştiğinde tekil indeks üzerinden eşitlik sorgusu yapılır. Sipariş listesinde `OFFSET/FETCH` ile sunucu taraflı sayfalama kullanılır.

## Veritabanı tasarımı

```text
Cities 1───* Customers 1───* Orders 1───* OrderDetails *───1 Products *───1 Categories
                              │
                              └───1 Payments
         Cities 1───* Orders (sipariş anındaki şehir)
```

| Tablo | Sentetik kayıt adedi | Rol |
| --- | ---: | --- |
| Cities | 81 | İl ve bölge |
| Categories | 30 | Ürün kategorisi |
| Products | 5.000 | Ürün, fiyat, stok, görsel |
| Customers | 100.000 | Ad, e-posta, şehir |
| Orders | 2.000.000 | Sipariş no, tarih, tutar, durum |
| OrderDetails | 3.500.000 | Kalem, adet, satır tutarı |
| Payments | 2.000.000 | Sipariş başına bir ödeme |

Sipariş tarihleri 1 Ocak 2024 ile veri üretim günü arasındadır. İstanbul, Ankara ve İzmir daha sık seçilir. Kasım, Aralık, hafta sonu ve kampanya günleri daha yoğundur. Sipariş numaraları `SP` ile başlar. Durumlar: Tamamlandı, Kargoda, Beklemede, İptal, İade.

2.000.000 sipariş / 100.000 müşteri oranı, sentetik veri setindeki 12 aylık tekrar alışveriş oranını yükseltir. Daha kısa bir aralık seçildiğinde oran düşer.

## Uygulama ekranları

Aşağıdaki görseller projenin mevcut gerçek uygulama ekran görüntüleridir.

### 01 · Gösterge paneli

Varsayılan aralık son 12 aydır. Kartlar ve grafikler seçilen tarih aralığı için yeniden sorgulanır. Ekran görüntüsü README'nin üst kısmında yer alır.

### 02 · Sipariş yönetimi

Arama, şehir, durum, tutar ve tarih filtreleri sunucuda uygulanır. Sayfalama `OFFSET/FETCH` kullanır.

![Sipariş yönetimi](docs/screenshots/siparisler.png)

### 03 · Sipariş detayı

Sipariş satırına tıklanınca ödeme ve kalemler aynı veritabanından gelir.

![Sipariş detayı](docs/screenshots/siparis-detay.png)

### 04 · Satış analizi

Önceki dönemle karşılaştırma, tekrar alışveriş oranı ve en yüksek cirolu müşteriler.

![Satış analizi](docs/screenshots/satis-analizi.png)

### 05 · Ürün ve kategori yönetimi

Her iki modül de `DapperProjectDb` içindeki kataloğu okur.

| Ürünler | Kategoriler |
| --- | --- |
| ![Ürünler](docs/screenshots/urunler.png) | ![Kategoriler](docs/screenshots/kategoriler.png) |
| ![Yeni ürün](docs/screenshots/urun-ekle.png) | ![Yeni kategori](docs/screenshots/kategori-ekle.png) |
| ![Ürün güncelle](docs/screenshots/urun-guncelle.png) | ![Kategori güncelle](docs/screenshots/kategori-guncelle.png) |

## Kurulum

### Gereksinimler

- .NET 8 SDK
- SQL Server Express (performans ölçümleri SQL Server 2022 Express üzerindedir)
- SQL betikleri için `sqlcmd`
- Üretim verisi içermeyen, ayrı bir yerel demo veritabanı

### 1 · Veritabanı bağlantısını yapılandırma

SQL Server Express çalışır durumda olmalıdır. Web projesinin bağlantı bilgisi `DapperApp.Web/appsettings.json` içindeki `ConnectionStrings:SqlConnection` anahtarındadır. Repository'deki varsayılan sunucu `CEMRE\SQLEXPRESS`, web veritabanı `DapperProjectDb` olarak belirlenmiştir. Gerekirse sunucu adını kendi ortamına göre değiştir.

### 2 · Sentetik veri üretimi

İlk çalıştırma `SalesPulseDb` oluşturur, 2 milyon sipariş yazar ve indeksli süreleri ölçer.

```powershell
dotnet run --project SalesPulse.DataGen
```

Farklı sunucu için komutun sonuna `-- --server "SUNUCU\INSTANCE"` eklenebilir.

> [!WARNING]
> Veri üreticisinin `--force` seçeneği `SalesPulseDb` veritabanını silip yeniden oluşturur. Yalnızca silinmesi güvenli bir yerel demo veritabanında kullan; gerekli verilerin yedeğini al.

### 3 · Veriyi web projesinin veritabanına aktarma

Hedef demo veritabanının mevcut olduğundan emin ol. Repository kök dizininde aşağıdaki komutları çalıştır (gerekirse sunucu adını değiştir):

```powershell
sqlcmd -S "CEMRE\SQLEXPRESS" -E -C -d DapperProjectDb -I -t 0 -i database\05_copy_into_dapperproject.sql
sqlcmd -S "CEMRE\SQLEXPRESS" -E -C -d DapperProjectDb -I -t 0 -i database\03_indexes.sql
```

> [!WARNING]
> Kopya betiği `DapperProjectDb` içindeki mevcut kategori ve ürün satırlarını satış kataloğuyla değiştirir. Betiği çalıştırmadan önce incele ve ayrı bir demo veritabanı kullan.

### 4 · İsteğe bağlı SQL Server bellek ayarı

Mevcut kurulum notlarında, SQL Server Express analitik sorguları bellek izni bekliyorsa 16 GB RAM olan bir makine için aşağıdaki ayar önerilmiştir. Bu, uygulamanın zorunlu gereksinimi değil sunucu düzeyinde bir değişikliktir. Uygulamadan önce ortamın bellek kapasitesini ve yetkilerini değerlendir; sonuçlar ortama göre değişebilir.

```sql
EXEC sp_configure 'show advanced options', 1;
RECONFIGURE;
EXEC sp_configure 'min server memory (MB)', 1024;
RECONFIGURE;
```

### 5 · Web uygulamasını çalıştırma

```powershell
dotnet run --project DapperApp.Web --launch-profile http
```

Adres: `http://localhost:5036`

---

**Cemre Eryılmaz** · [.NET Backend Developer — GitHub](https://github.com/cemreeryilmaz) · [LinkedIn](https://www.linkedin.com/in/cemreeryilmaz/)
