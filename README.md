# Tugas Besar MK Analisis Kompleksitas Algoritma (AKA)

**Judul:** Analisis Perbandingan Efisiensi Algoritma Counting Sort Iteratif dan Rekursif pada Pengelompokan dan Pengurutan Jam Puncak Konsumsi Energi Rumah Tangga  
**Topik:** 25 — Counting Sort `O(n + k)` (Domain: Energi & Smart Household)  
**Dataset:** [Household Energy Consumption (Kaggle)](https://www.kaggle.com/datasets/samxsam/household-energy-consumption)

## Anggota Kelompok 8 (Kelas DS-49-01 | Kode Dosen: OCH)
1. **Nurul Aulia Zainal** (103052530012)
2. **Fathiya Alya Ruasnadita** (103052500023)

## Struktur Repository
- `tubes_aka_counting_sort.py` — Kode sumber utama Counting Sort Iteratif dan Rekursif beserta menu interaktif, tabel perbandingan, dan visualisasi grafik.
- `requirements.txt` — Daftar library Python yang dibutuhkan.
- `household_energy_consumption.csv` — Dataset konsumsi energi rumah tangga (jam puncak `0–23`, `k = 24`).
- `grafik_running_time.png` — Grafik perbandingan *running time* iteratif vs rekursif.

## Cara Menjalankan Program
1. Pastikan Python 3 sudah terpasang, lalu instal dependensi:
   ```bash
   pip install -r requirements.txt
   ```
2. Pastikan file `tubes_aka_counting_sort.py` dan `household_energy_consumption.csv` berada pada folder yang sama.
3. Jalankan program melalui terminal:
   ```bash
   python tubes_aka_counting_sort.py
   ```
   *(Program juga dapat dijalankan langsung pada Google Colaboratory dengan mengunggah file CSV ke panel Files).*
4. Pilih menu `1–5` (pilih menu **4** untuk *benchmark* lengkap beserta tabel dan grafik).

## Ringkasan Hasil Pengujian (`k = 24`)
| Ukuran Masukan (`n`) | Iteratif (ms) | Rekursif (ms) | Selisih (ms) | Rasio (Rek / Iter) |
| :---: | :---: | :---: | :---: | :---: |
| 10 | 0,0144 | 0,0101 | -0,0043 | 0,71x |
| 100 | 0,0225 | 0,0369 | +0,0144 | 1,64x |
| 250 | 0,0458 | 0,1323 | +0,0865 | 2,89x |
| 500 | 0,1017 | 0,3186 | +0,2169 | 3,13x |
| 1.000 | 0,2150 | 0,7861 | +0,5711 | 3,66x |
| 2.000 | 0,4577 | 1,4267 | +0,9690 | 3,12x |
| 3.000 | 0,6203 | 2,5248 | +1,9045 | 4,07x |
