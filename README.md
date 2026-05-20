# Veri Ön İşleme Teknikleri ve Analiz Çalışması

Bu proje, **Pima Indians Diabetes** veri kümesinin belirli nitelikleri üzerinde veri ön işleme, istatistiksel analiz, normalizasyon, ayrıklaştırma ve bilgi kazancı (Information Gain) hesaplamalarını gerçekleştiren bir Python çalışmasıdır. 

Jupyter Notebook (`.ipynb`) ortamından dönüştürülmüş olup, hem etkileşimli ortamlarda hem de doğrudan komut satırından sorunsuz şekilde çalışacak şekilde optimize edilmiştir.

---

## 📊 Kullanılan Nitelikler (Attributes)

Veri kümesindeki 9 nitelik arasından çalışmada özellikle aşağıdaki **ilk 4 nitelik** ve **sınıf bilgisi** kullanılmıştır:
1. **Preg**: Hamile kalma sayısı (Ayrık nitelik)
2. **Plas**: Sözlü glikoz tolerans testinde 2 saatlik plazma glikoz konsantrasyonu (Sürekli nitelik)
3. **Pres**: Diyastolik kan basıncı (Sürekli nitelik)
4. **Skin**: Triceps cilt kıvrım kalınlığı (Sürekli nitelik)
5. **Class**: Sınıf etiketi (`tested_negative`, `tested_positive`)

---

## 🛠️ Kurulum ve Çalıştırma Adımları

Projenin bağımlılıklarını sisteminizden izole bir şekilde kurup çalıştırmak için aşağıdaki adımları izleyin:

### 1. Sanal Ortam Oluşturma (Create venv)
Terminalinizde proje dizinine gidin ve aşağıdaki komutu çalıştırın:
* **Windows:**
  ```bash
  python -m venv .venv
  ```
* **macOS / Linux:**
  ```bash
  python3 -m venv .venv
  ```

### 2. Sanal Ortamı Aktifleştirme (Activate)
* **Windows (PowerShell):**
  ```powershell
  .venv\Scripts\Activate.ps1
  ```
* **Windows (CMD - Komut İstemi):**
  ```cmd
  .venv\Scripts\activate.bat
  ```
* **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```

### 3. Gerekli Kütüphanelerin Yüklenmesi
Sanal ortam aktifken gerekli veri analizi ve görselleştirme kütüphanelerini kurun:
```bash
pip install pandas numpy matplotlib
```

### 4. Kodu Çalıştırma
Tüm işlemleri ve analizleri başlatmak için:
```bash
python 258229062003_SalihaIptes.py
```

> **Not:** `pima.dat` veri dosyasının, kod dosyasıyla aynı dizinde yer alması gerekmektedir.

---

## 📈 Yapılan İşlemler ve Analizler

Script çalıştırıldığında sırasıyla aşağıdaki adımlar konsola yazdırılır ve grafikler gösterilir:

### 1. Bölüm: Tanımlayıcı İstatistikler
* Her nitelik için **Beş Sayı Özeti** (Min, Q1, Medyan, Q3, Max), **Ortalama**, **Mod**, **Çeyrekler Açıklığı (IQR)**, **Varyans** ve **Standart Sapma** hesaplanır.
* IQR yöntemi kullanılarak alt/üst sınırlar belirlenir ve **aykırı değerlerin (outliers)** sayısı ile listesi çıkartılır.
* Her nitelik için matplotlib ile **Kutu Diyagramları (Boxplot)** çizilir.

### 2. Bölüm: Veri Dönüşümleri (Normalizasyon & Ayrıklaştırma)
* **Min-Max Normalizasyonu:** Veriler $[0, 1]$ aralığına ölçeklenir.
* **Z-Score Normalizasyonu:** Veriler ortalaması $0$, standart sapması $1$ olacak şekilde standartlaştırılır.
* **Eşit Genişlik Ayrıklaştırma (Equal-Width Discretization):** Sürekli nitelikler $n=5$ eşit aralığa bölünerek ayrıklaştırılır ve frekans tabanlı histogramlar çizilir.

### 3. Bölüm: Bilgi Kazancı (Information Gain) Hesaplama
* Sınıf niteliğine (`Class`) göre veri kümesinin **Toplam Entropisi $H(S)$** hesaplanır.
* Sürekli nitelikler için $4$ ve $5$ aralıklı eşit genişlik ayrıklaştırmaları yapılarak **Bilgi Kazançları (IG)** hesaplanır ve karşılaştırmalı tablo olarak sunulur.

---

## 📂 Proje Yapısı

```text
258229062003_SalihaIptes/
│
├── pima.dat                     # Orijinal veri kümesi dosyası
├── pima-names.txt               # Veri kümesi nitelik tanımları
├── 258229062003_SalihaIptes.py  # Çalıştırılabilir Python script'i
├── 258229062003_SalihaIptes.ipynb # Çalışmanın orijinal Jupyter Notebook dosyası
└── README.md                    # Proje açıklama dokümanı
```
