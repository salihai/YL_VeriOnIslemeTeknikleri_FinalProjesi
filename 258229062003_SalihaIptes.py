# ==============================================================================
# VERİ ÖN İŞLEME TEKNİKLERİ VE ANALİZ SCRIPT'İ
# Kullanılan Nitelikler: Preg, Plas, Pres, Skin
# 258229062003 Saliha İpteş
# .ipynb dosyasından çıktılar direkt görülebilir. .ipynb dosyası açılamazsa bu dosyadaki 
# komutları sırasıyla çalıştırarak aynı çıktılara ulaşabilirsiniz.
# 
# KURULUM VE ÇALIŞTIRMA ADIMLARI (SETUP & RUN INSTRUCTIONS):
# 
# 1. Sanal Ortam Oluşturma (Create Virtual Environment):
#    Windows:
#        python -m venv .venv
#    macOS / Linux:
#        python3 -m venv .venv
#
# 2. Sanal Ortamı Aktif Etme (Activate Virtual Environment):
#    Windows (PowerShell):
#        .venv\Scripts\Activate.ps1
#    Windows (CMD - Komut İstemi):
#        .venv\Scripts\activate.bat
#    macOS / Linux:
#        source .venv/bin/activate
#
# 3. Gerekli Kütüphaneleri Yükleme (Install Dependencies):
#    pip install pandas numpy matplotlib
#
# 4. Kodu Çalıştırma (Run the Code):
#    python 258229062003_SalihaIptes.py
#
# Not: 'pima.dat' veri dosyasının bu kod dosyasıyla aynı dizinde olması gerekmektedir.
# ==============================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import math
import os


try:
    from IPython.display import display
except ImportError:
    display = print

# Çıktı klasörlerini oluştur (tables/ ve figures/)
#os.makedirs('tables', exist_ok=True)
#os.makedirs('figures', exist_ok=True)

# ----------------- VERİ SETİ YÜKLEME -----------------
data_file_path = 'pima.dat'

if not os.path.exists(data_file_path):
    raise FileNotFoundError(f"'{data_file_path}' dosyası bulunamadı! Lütfen bu script ile aynı klasöre koyun.")

print("pima.dat dosyasının ilk 20 satırı okunuyor:")
with open(data_file_path, 'r', encoding='utf-8') as f:
    for i in range(20):
        print(f"{i}: {f.readline().strip()}")

print("\nVeri seti okunuyor ve sütunlar isimlendiriliyor...")
df = pd.read_csv(data_file_path, comment='@', header=None, sep=',')
df.columns = ['Preg', 'Plas', 'Pres', 'Skin', 'Insu', 'Mass', 'Pedi', 'Age', 'Class']

# Orijinal veriyi CSV olarak kaydet
# df.to_csv(os.path.join('tables', 'pima.csv'), index=False)

print("\nVeri Seti İlk 5 Satır:")
print(df.head())

print("\nVeri Seti Bilgileri:")
df.info()

print("\nBenzersiz Değer Sayıları:")
print(df.nunique())

# Ödevde kullanılacak nitelikler
attributes = ['Preg', 'Plas', 'Pres', 'Skin']
df_selected = df[attributes + ['Class']].copy()
# df_selected.to_csv(os.path.join('tables', 'df_selected.csv'), index=False)

print("\nSeçilen Niteliklerin İlk 5 Satırı (Preg, Plas, Pres, Skin):")
print(df_selected.head())


# ----------------- BÖLÜM 1: İSTATİSTİKLER -----------------
def five_number_summary(series):
    '''
    Beş sayı özeti (Five number summary): min, Q1, M, Q3, max
    '''
    return {
        'Min': series.min(),
        'Q1': series.quantile(0.25),
        'Medyan (M)': series.median(),
        'Q3': series.quantile(0.75),
        'Max': series.max()
    }

print("\nBeş Sayı Özeti (Five Number Summary):")
for attr in attributes:
    summary = five_number_summary(df_selected[attr])
    print(f"\n-{attr}")
    for k, v in summary.items():
        print(f"  {k}: {v}")

def mean(series):
    '''
    Ortalama (Mean): sum(xi) / n
    '''
    return series.mean()

print("\nOrtalama (Mean):")
for attr in attributes:
    print(f"  {attr}: {mean(df_selected[attr]):.4f}")

def mode(series):
    '''
    Mod (Mode): En sık tekrar eden değer/değerler
    '''
    return series.mode().tolist()

print("\nMod (Mode):")
for attr in attributes:
    print(f"  {attr}: {mode(df_selected[attr])}")

def InterQuartile_Range(series):
    '''
    Çeyrekler arası aralık (Inter-quartile range): IQR = Q3 - Q1
    '''
    Q1 = series.quantile(0.25)
    Q3 = series.quantile(0.75)
    return Q3 - Q1

print("\nÇeyrekler arası aralık (IQR):")
for attr in attributes:
    print(f"  {attr}: {InterQuartile_Range(df_selected[attr]):.4f}")

def variance(series):
    '''
    Varyans (Variance): sum((xi - mean)^2) / (n-1)
    '''
    return series.var()

print("\nVaryans (Variance):")
for attr in attributes:
    print(f"  {attr}: {variance(df_selected[attr]):.4f}")

def standard_deviation(series):
    '''
    Standart Sapma (Standard Deviation): sqrt(varyans)
    '''
    return series.std()

print("\nStandart Sapma (Standard Deviation):")
for attr in attributes:
    print(f"  {attr}: {standard_deviation(df_selected[attr]):.4f}")

def outlier(series):
    '''
    Aykırı değerler (Outliers): IQR yöntemi
    Alt sınır = Q1 - 1.5 * IQR
    Üst sınır = Q3 + 1.5 * IQR
    '''
    Q1  = series.quantile(0.25)
    Q3  = series.quantile(0.75)
    IQR = Q3 - Q1
    alt_sinir = Q1 - 1.5 * IQR
    ust_sinir = Q3 + 1.5 * IQR
    aykiri_degerler = series[(series < alt_sinir) | (series > ust_sinir)]
    return {
        'Alt Sınır': alt_sinir,
        'Üst Sınır': ust_sinir,
        'Aykırı Değer Sayısı': len(aykiri_degerler),
        'Aykırı Değerler': sorted(aykiri_degerler.unique().tolist())
    }

print("\nAykırı Değerler (Outliers):")
for attr in attributes:
    result = outlier(df_selected[attr])
    print(f"\n[{attr}]")
    for k, v in result.items():
        print(f"  {k}: {v}")


# ----------------- KUTU DİYAGRAMLARI (BOXPLOTS) -----------------
def boxplot(df_in, attributes):
    '''
    Her bir nitelik için kutu diyagramı (Boxplot) çizimi
    '''
    for attr in attributes:
        fig, ax = plt.subplots(figsize=(10, 4))
        fig.suptitle(f'{attr} - Kutu Diyagramı (Boxplot)', fontsize=14, fontweight='bold')

        ax.boxplot(df_in[attr].dropna(), vert=False, patch_artist=True,
                   boxprops=dict(facecolor='lightblue', color='navy'),
                   medianprops=dict(color='red', linewidth=2),
                   whiskerprops=dict(color='navy'),
                   capprops=dict(color='navy'),
                   flierprops=dict(marker='o', color='orange', markersize=5))

        ax.set_xlabel('Değer')
        ax.set_yticks([])

        Q1  = df_in[attr].quantile(0.25)
        Q3  = df_in[attr].quantile(0.75)
        med = df_in[attr].median()
        ax.text(med, 1.15, f'Med={med:.1f}', ha='center', fontsize=9, color='red')
        ax.text(Q1,  0.85, f'Q1={Q1:.1f}',  ha='center', fontsize=9, color='navy')
        ax.text(Q3,  0.85, f'Q3={Q3:.1f}',  ha='center', fontsize=9, color='navy')

        plt.tight_layout()
        save_path = os.path.join('figures', f'boxplot_{attr}.png')
        # plt.savefig(save_path, dpi=300, bbox_inches='tight')
        # print(f"Kutu diyagramı kaydedildi: {save_path}")
        plt.show()

print("\nKutu diyagramları çiziliyor ve kaydediliyor...")
boxplot(df_selected, attributes)


# ----------------- ÖZET TABLOSU -----------------
rows = []
for attr in attributes:
    s   = df_selected[attr]
    Q1  = s.quantile(0.25)
    Q3  = s.quantile(0.75)
    IQR = Q3 - Q1
    alt = Q1 - 1.5 * IQR
    ust = Q3 + 1.5 * IQR
    outliers = sorted(s[(s < alt) | (s > ust)].unique().tolist())
    rows.append({
        'Nitelik'            : attr,
        'Min'                : s.min(),
        'Q1'                 : round(Q1, 4),
        'Medyan'             : s.median(),
        'Q3'                 : round(Q3, 4),
        'Max'                : s.max(),
        'Ortalama'           : round(s.mean(), 4),
        'Mod'                : s.mode().tolist(),
        'IQR'                : round(IQR, 4),
        'Varyans'            : round(s.var(), 4),
        'Std Sapma'          : round(s.std(), 4),
        'Alt Sınır'          : round(alt, 4),
        'Üst Sınır'          : round(ust, 4),
        'Aykırı Değer Sayısı': len(s[(s < alt) | (s > ust)]),
        'Aykırı Değerler'    : outliers
    })

summary_df = pd.DataFrame(rows).set_index('Nitelik')

display_cols = ['Min','Q1','Medyan','Q3','Max','Ortalama','Mod','IQR','Varyans','Std Sapma',
                'Alt Sınır','Üst Sınır','Aykırı Değer Sayısı']

print('\nBölüm 1 - İstatistik Özet Tablosu:')
display(summary_df[display_cols].T)
# summary_df[display_cols].T.to_csv(os.path.join('tables', 'summary_df.csv'))

print('\nAykırı Değerler Listesi:')
for attr in attributes:
    print(f'  {attr}: {summary_df.loc[attr, "Aykırı Değerler"]}')


# ----------------- BÖLÜM 2a: NORMALİZASYON -----------------
def min_max_normalization(series):
    '''
    Min-Max Normalizasyon: x_norm = (x - min) / (max - min)
    Sonuç [0, 1] aralığına taşınır.
    '''
    x_min = series.min()
    x_max = series.max()
    return (series - x_min) / (x_max - x_min)

print("\n--- Min-Max Normalizasyon ---")
df_minmax = df_selected[attributes].copy()

for attr in attributes:
    df_minmax[attr] = min_max_normalization(df_selected[attr])
    print(f"\n{attr}: İlk 5 normalize değer:")
    print(df_minmax[attr].head().values)
    print(f"  Min: {df_minmax[attr].min():.4f}, Max: {df_minmax[attr].max():.4f}")

print("\nMin-Max Normalize Tablo (İlk 5 Satır):")
print(df_minmax.head())
# df_minmax.to_csv(os.path.join('tables', 'df_minmax.csv'), index=False)

def z_score_normalization(series):
    '''
    Z-Score Normalizasyon: z = (x - mean) / std
    Sonuç ortalama=0, std=1 olacak şekilde standartlaştırılır.
    '''
    mu    = series.mean()
    sigma = series.std()
    return (series - mu) / sigma

print("\n--- Z-Score Normalizasyon ---")
df_zscore = df_selected[attributes].copy()

for attr in attributes:
    df_zscore[attr] = z_score_normalization(df_selected[attr])
    print(f"\n{attr}: İlk 5 z-score değer:")
    print(df_zscore[attr].head().values)
    print(f"  Ortalama: {df_zscore[attr].mean():.6f}, Std: {df_zscore[attr].std():.4f}")

print("\nZ-Score Normalize Tablo (İlk 5 Satır):")
print(df_zscore.head())
# df_zscore.to_csv(os.path.join('tables', 'df_zscore.csv'), index=False)


# ----------------- BÖLÜM 2b: AYRIKLAŞTIRMA (DISCRETIZATION) -----------------
continuous = ['Plas', 'Pres', 'Skin']  # Sürekli nitelikler
discrete = ['Preg']                   # Ayrık nitelik

def original_histogram(df_in, attributes):
    '''
    Ayrıklaştırma öncesi orijinal verinin frekans tabanlı histogram grafikleri
    '''
    fig, axes = plt.subplots(1, len(attributes), figsize=(16, 5))
    fig.suptitle('Orijinal Veri - Frekans Tabanlı Histogramlar', fontsize=14, fontweight='bold')

    for i, attr in enumerate(attributes):
        axes[i].hist(df_in[attr], color='steelblue', edgecolor='black', alpha=0.8)
        axes[i].set_title(attr, fontsize=12)
        axes[i].set_xlabel('Değer')
        axes[i].set_ylabel('Frekans')

    plt.tight_layout()
    save_path = os.path.join('figures', 'original_histograms.png')
    # plt.savefig(save_path, dpi=300, bbox_inches='tight')
    # print(f"Orijinal histogram grafikleri kaydedildi: {save_path}")
    plt.show()

print("\nOrijinal veri histogram grafikleri çiziliyor...")
original_histogram(df_selected, continuous)

def n_equal_width(series, n):
    '''
    n Eşit Genişlik Ayrıklaştırma (n Equal-Width Discretization)
    Aralık genişliği: w = (max - min) / n
    Her değer hangi bin'e düştüğü etiketle gösterilir.
    '''
    x_min = series.min()
    x_max = series.max()
    w = (x_max - x_min) / n

    bins   = [x_min + i * w for i in range(n + 1)]
    labels = [f"[{bins[i]:.2f}, {bins[i+1]:.2f})" for i in range(n)]
    labels[-1] = f"[{bins[-2]:.2f}, {bins[-1]:.2f}]"

    discretized = pd.cut(series, bins=bins, labels=labels, include_lowest=True)
    return discretized, bins, labels

n = 5
print(f"\n--- {n} Eşit Genişlik Ayrıklaştırma ---")
df_discretized = df_selected[continuous].copy()

for attr in continuous:
    disc, bins, labels = n_equal_width(df_selected[attr], n)
    df_discretized[attr] = disc
    print(f"\n{attr} Aralıkları:")
    for label in labels:
        print(f"  {label}")

print("\nAyrıklaştırılmış Tablo (İlk 5 Satır):")
print(df_discretized.head())
# df_discretized.to_csv(os.path.join('tables', 'df_discretized.csv'), index=False)

def frequency_based_histogram_graph(df_in, attributes, n):
    '''
    n Eşit Genişlik ayrıklaştırma sonrası frekans tabanlı histogram grafikleri
    '''
    fig, axes = plt.subplots(1, len(attributes), figsize=(16, 5))
    fig.suptitle(f'Ayrıklaştırma Sonrası Frekans Tabanlı Histogramlar ({n} Eşit Genişlik)', fontsize=14, fontweight='bold')

    for i, attr in enumerate(attributes):
        disc, bins, labels = n_equal_width(df_in[attr], n)
        freq = disc.value_counts().sort_index()

        axes[i].bar(range(len(freq)), freq.values, color='steelblue', edgecolor='black', alpha=0.8)
        axes[i].set_title(attr, fontsize=12)
        axes[i].set_xlabel('Aralık (Bin)')
        axes[i].set_ylabel('Frekans')
        axes[i].set_xticks(range(len(freq)))
        axes[i].set_xticklabels([str(l) for l in freq.index], rotation=30, ha='right', fontsize=7)

        for j, val in enumerate(freq.values):
            axes[i].text(j, val + 0.5, str(val), ha='center', fontsize=8)

    plt.tight_layout()
    save_path = os.path.join('figures', 'discretizated_histograms.png')
    # plt.savefig(save_path, dpi=300, bbox_inches='tight')
    # print(f"Ayrıklaştırılmış histogram grafikleri kaydedildi: {save_path}")
    plt.show()

print("\nAyrıklaştırılmış veri histogram grafikleri çiziliyor...")
frequency_based_histogram_graph(df_selected, continuous, n)


# ----------------- BÖLÜM 3: BİLGİ KAZANCI (INFORMATION GAIN) -----------------
def entropy(labels):
    '''
    Entropi (Entropy): H(S) = -sum(p_i * log2(p_i))
    '''
    n = len(labels)
    if n == 0:
        return 0.0
    counts = labels.value_counts()
    probs  = counts / n
    return -sum(p * math.log2(p) for p in probs if p > 0)

def information_gain(df_in, attribute, target='Class'):
    '''
    Bilgi Kazancı (Information Gain):
    IG(S, A) = H(S) - sum_v [ |S_v|/|S| * H(S_v) ]
    '''
    H_S = entropy(df_in[target])  # toplam entropi
    n   = len(df_in)

    weighted_entropy = 0.0
    for value, subset in df_in.groupby(attribute):
        weight = len(subset) / n
        weighted_entropy += weight * entropy(subset[target])

    return H_S - weighted_entropy

def discrete_information_gain(df_in, attributes, target='Class'):
    '''
    Ayrık nitelikler için doğrudan bilgi kazancı hesabı
    Ayrıklaştırma uygulanmaz, orijinal değerler kullanılır.
    '''
    df_disc = df_in[[target]].copy()
    for attr in attributes:
        df_disc[attr] = df_in[attr].astype(str)

    H_S = entropy(df_disc[target])
    print(f"\n--- Ayrık Nitelik Bilgi Kazancı Sonuçları ---")
    print(f"Toplam Entropi H(S): {H_S:.6f}\n")

    ig_results = {}
    for attr in attributes:
        ig = information_gain(df_disc, attr, target)
        ig_results[attr] = ig
        print(f"  IG({attr}) [Ayrık]: {ig:.6f}")

    return ig_results

ig_discrete = discrete_information_gain(df_selected, discrete)

def four_equal_width(df_in, attributes, target='Class', n=4):
    '''
    4 Eşit Genişlik ayrıklaştırma + Bilgi Kazancı hesabı
    '''
    df_disc = df_in[[target]].copy()
    for attr in attributes:
        disc, _, _ = n_equal_width(df_in[attr], n)
        df_disc[attr] = disc.astype(str)

    print(f"\n--- {n} Eşit Genişlik Bilgi Kazancı Sonuçları ---")
    H_S = entropy(df_disc[target])
    print(f"Toplam Entropi H(S): {H_S:.6f}\n")
    ig_results = {}
    for attr in attributes:
        ig = information_gain(df_disc, attr, target)
        ig_results[attr] = ig
        print(f"  IG({attr}): {ig:.6f}")

    best = max(ig_results, key=ig_results.get)
    print(f"\n  En yüksek bilgi kazancı: {best} = {ig_results[best]:.6f}")
    return ig_results

ig_4 = four_equal_width(df_selected, continuous)

def five_equal_width(df_in, attributes, target='Class', n=5):
    '''
    5 Eşit Genişlik ayrıklaştırma + Bilgi Kazancı hesabı
    '''
    df_disc = df_in[[target]].copy()
    for attr in attributes:
        disc, _, _ = n_equal_width(df_in[attr], n)
        df_disc[attr] = disc.astype(str)

    print(f"\n--- {n} Eşit Genişlik Bilgi Kazancı Sonuçları ---")
    H_S = entropy(df_disc[target])
    print(f"Toplam Entropi H(S): {H_S:.6f}\n")

    ig_results = {}
    for attr in attributes:
        ig = information_gain(df_disc, attr, target)
        ig_results[attr] = ig
        print(f"  IG({attr}): {ig:.6f}")

    best = max(ig_results, key=ig_results.get)
    print(f"\n  En yüksek bilgi kazancı: {best} = {ig_results[best]:.6f}")
    return ig_results

ig_5 = five_equal_width(df_selected, continuous)


# ----------------- BİLGİ KAZANCI KARŞILAŞTIRMA TABLOSU -----------------
ig_comparison_df = pd.DataFrame({
    'Nitelik'   : continuous + discrete,
    'IG (4 EW)' : [f"{ig_4[attr]:.6f}" for attr in continuous] + ['-' for _ in discrete],
    'IG (5 EW)' : [f"{ig_5[attr]:.6f}" for attr in continuous] + ['-' for _ in discrete],
    'IG (Ayrık)': ['-' for _ in continuous] + [f"{ig_discrete[attr]:.6f}" for attr in discrete]
}).set_index('Nitelik')

print('\n--- Bilgi Kazancı Karşılaştırma Tablosu ---')
display(ig_comparison_df)

# ig_comparison_df.to_csv(os.path.join('tables', 'ig_comparison_df.csv'))

print("\nTüm işlemler başarıyla tamamlandı!")
