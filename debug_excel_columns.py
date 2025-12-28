#!/usr/bin/env python3
"""Excel dosyalarındaki GERÇEK sütunları göster"""
import pandas as pd
import os

print('=' * 80)
print('📋 EXCEL DOSYASI SÜTUN ANALİZİ')
print('=' * 80)

excel_files = {
    'Yakıt': 'data/1motorin.xls',
    'Beton Satış': 'data/1beton_satis.xls',
    'Kantar Satış': 'data/1kantar_satis.xls'
}

for name, filepath in excel_files.items():
    if not os.path.exists(filepath):
        print(f'\n❌ {name}: {filepath} BULUNAMADI!')
        continue

    print(f'\n{"="*80}')
    print(f'📄 {name}: {filepath}')
    print(f'{"="*80}')

    try:
        # Excel'i oku
        df = pd.read_excel(filepath)

        print(f'\n✓ Toplam Satır: {len(df)}')
        print(f'\n✓ ORJİNAL SÜTUNLAR ({len(df.columns)} adet):')
        for i, col in enumerate(df.columns, 1):
            print(f'   {i:2d}. "{col}"')

        # Normalize edilmiş sütunları göster
        df_norm = df.copy()
        df_norm.columns = df_norm.columns.str.strip().str.lower()
        df_norm.columns = df_norm.columns.str.replace('ı', 'i').str.replace('ğ', 'g').str.replace('ü', 'u').str.replace('ş', 's').str.replace('ö', 'o').str.replace('ç', 'c')
        df_norm.columns = df_norm.columns.str.replace(' ', '_').str.replace('.', '')

        print(f'\n✓ NORMALİZE EDİLMİŞ SÜTUNLAR:')
        for i, col in enumerate(df_norm.columns, 1):
            print(f'   {i:2d}. "{col}"')

        # İlk 3 satır örneği
        print(f'\n✓ İLK 3 SATIR ÖRNEĞİ:')
        print(df.head(3).to_string(max_cols=10, max_colwidth=30))

        # Boş olmayan sütunlar
        print(f'\n✓ DOLU SÜTUNLAR (boş olmayan kayıt sayısı):')
        for col in df.columns:
            non_null_count = df[col].notna().sum()
            if non_null_count > 0:
                print(f'   - {col}: {non_null_count}/{len(df)} ({non_null_count/len(df)*100:.1f}%)')

    except Exception as e:
        print(f'\n❌ HATA: {e}')

print(f'\n{"="*80}')
print('\n🎯 SONUÇ:')
print('   - Eğer "Birim Fiyat" veya "Satır Tutarı" sütunu YOKSA,')
print('     maliyet hesaplamaları SIFIR çıkar!')
print('   - Eğer "KM Bilgisi" sütunu YOKSA, km analizleri çalışmaz!')
print('=' * 80)
