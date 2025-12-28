#!/usr/bin/env python3
"""
Supabase'deki mevcut kayıtların eksik birim_fiyat ve satir_tutari değerlerini hesapla
"""
import os
import json
import urllib.request

# .env dosyasını manuel oku
def load_env():
    env_path = '.env'
    env_vars = {}
    if os.path.exists(env_path):
        with open(env_path, 'r') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    env_vars[key.strip()] = value.strip()
    return env_vars

env = load_env()
SUPABASE_URL = env.get('VITE_SUPABASE_URL')
SUPABASE_KEY = env.get('VITE_SUPABASE_ANON_KEY')

def fetch_records(offset=0, limit=1000):
    """Birim fiyat veya satır tutarı NULL olan kayıtları çek"""
    url = f'{SUPABASE_URL}/rest/v1/yakit?select=id,plaka,yakit_miktari,birim_fiyat,satir_tutari&limit={limit}&offset={offset}'

    req = urllib.request.Request(url)
    req.add_header('apikey', SUPABASE_KEY)
    req.add_header('Authorization', f'Bearer {SUPABASE_KEY}')

    with urllib.request.urlopen(req) as response:
        return json.loads(response.read().decode())

def update_record(record_id, birim_fiyat, satir_tutari):
    """Kaydı güncelle"""
    url = f'{SUPABASE_URL}/rest/v1/yakit?id=eq.{record_id}'

    data = {
        'birim_fiyat': str(birim_fiyat),
        'satir_tutari': str(satir_tutari)
    }

    req = urllib.request.Request(url, method='PATCH')
    req.add_header('apikey', SUPABASE_KEY)
    req.add_header('Authorization', f'Bearer {SUPABASE_KEY}')
    req.add_header('Content-Type', 'application/json')
    req.data = json.dumps(data).encode()

    with urllib.request.urlopen(req) as response:
        return response.status == 200 or response.status == 204

def main():
    print('=' * 80)
    print('🔧 EKSİK BİRİM FİYAT VE SATIR TUTARI HESAPLANIYOR')
    print('=' * 80)

    updated = 0
    skipped = 0
    offset = 0
    limit = 1000

    while True:
        records = fetch_records(offset, limit)
        if not records:
            break

        print(f'\n✓ Batch: {offset} - {offset + len(records)}')

        for record in records:
            record_id = record['id']
            plaka = record.get('plaka', 'N/A')
            yakit_miktari_str = record.get('yakit_miktari')
            birim_fiyat_str = record.get('birim_fiyat')
            satir_tutari_str = record.get('satir_tutari')

            # Yakıt miktarı yoksa atla
            if not yakit_miktari_str or yakit_miktari_str == '':
                skipped += 1
                continue

            try:
                yakit_miktari = float(yakit_miktari_str)
            except:
                skipped += 1
                continue

            if yakit_miktari <= 0:
                skipped += 1
                continue

            # Birim fiyat ve satır tutarını parse et
            birim_fiyat = None
            satir_tutari = None

            if birim_fiyat_str and birim_fiyat_str != '':
                try:
                    birim_fiyat = float(birim_fiyat_str)
                except:
                    pass

            if satir_tutari_str and satir_tutari_str != '':
                try:
                    satir_tutari = float(satir_tutari_str)
                except:
                    pass

            # Eksik olanları hesapla
            needs_update = False

            if birim_fiyat is None and satir_tutari is not None:
                # Satır tutarı var, birim fiyat yok → Geri hesapla
                birim_fiyat = satir_tutari / yakit_miktari
                needs_update = True
            elif satir_tutari is None and birim_fiyat is not None:
                # Birim fiyat var, satır tutarı yok → Hesapla
                satir_tutari = birim_fiyat * yakit_miktari
                needs_update = True
            elif birim_fiyat is None and satir_tutari is None:
                # İkisi de yok → Varsayılan 35 TL/litre
                birim_fiyat = 35.0
                satir_tutari = birim_fiyat * yakit_miktari
                needs_update = True

            if needs_update:
                try:
                    if update_record(record_id, round(birim_fiyat, 2), round(satir_tutari, 2)):
                        updated += 1
                        if updated % 50 == 0:
                            print(f'  ✓ {updated} kayıt güncellendi...')
                except Exception as e:
                    print(f'  ⚠️ Hata: {e}')
                    skipped += 1
            else:
                skipped += 1

        if len(records) < limit:
            break

        offset += limit

    print(f'\n{"=" * 80}')
    print(f'✅ TAMAMLANDI!')
    print(f'   - Güncellenen: {updated:,} kayıt')
    print(f'   - Atlanan: {skipped:,} kayıt')
    print(f'{"=" * 80}\n')

if __name__ == '__main__':
    main()
