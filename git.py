data_panen = {
    'lokasi1': {
        'nama_lokasi':'kebun a',
        'hasil_panen': {
            'padi': 1200,
            'jagung': 800,
            'kedelai': 500
        }
    },
    'lokasi2': {
        'nama_lokasi':'kebun b',
        'hasil_panen': {
            'padi': 1500,
            'jagung': 900,
            'kedelai': 450
        }
    },
    'lokasi3': {
        'nama_lokasi':'kebun c',
        'hasil_panen': {
            'padi': 1100,
            'jagung': 750,
            'kedelai': 600
        }
    },
    'lokasi4': {
        'nama_lokasi':'kebun d',
        'hasil_panen': {
            'padi': 1300,
            'jagung': 850,
            'kedelai': 550
        }
    },
    'lokasi5': {
        'nama_lokasi':'kebun e',
        'hasil_panen': {
            'padi': 1400,
            'jagung': 950,
            'kedelai': 480
        }
    }  
}

print(f'<==== SOAL 1 ====>\n')
for data in data_panen.values():
    print(f"Nama Lokasi : {data['nama_lokasi']}")
    print("Hasil Panen:")
    
    for jenis, jumlah in data['hasil_panen'].items():
        print(f"  {jenis} : {jumlah}")
    
print("-" * 30)

print(f'\n<==== SOAL 2 ====>\n')
jagung_lokasi2 = data_panen['lokasi2']['hasil_panen']['jagung']
print(f"Jumlah hasil panen jagung di lokasi2 adalah {jagung_lokasi2}")
print("-" * 30)

print(f'\n<==== SOAL 3 ====>\n')
nama_lokasi3 = data_panen['lokasi3']['nama_lokasi']
print(f"Nama lokasi dari lokasi3 adalah {nama_lokasi3}")
print("-" * 30)

print(f'\n<==== SOAL 4 ====>\n')
padi_per_lokasi = {}
kedelai_per_lokasi = {}

for data in data_panen.values():
    nama = data['nama_lokasi']
    padi_per_lokasi[nama] = data['hasil_panen']['padi']
    kedelai_per_lokasi[nama] = data['hasil_panen']['kedelai']

print("Jumlah panen padi tiap lokasi:")
print(padi_per_lokasi)

print("\nJumlah panen kedelai tiap lokasi:")
print(kedelai_per_lokasi)
print("-" * 30)

print(f'<==== SOAL 5 ====>\n')
for data in data_panen.values():
    nama = data['nama_lokasi']
    padi = data['hasil_panen']['padi']
    jagung = data['hasil_panen']['jagung']

    if padi > 1300 or jagung > 800:
        print(f"{nama} memerlukan perhatian khusus")
    else:
        print(f"{nama} dalam kondisi baik")

# perubahan berbeda di branch baru
