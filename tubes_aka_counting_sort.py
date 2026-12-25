"""
Tugas Besar Mata Kuliah Analisis Kompleksitas Algoritma (AKA)
Semester Ganjil 2026/2027 - S1 Sains Data, Telkom University

Topik   : Counting Sort (Iteratif vs Rekursif) - O(n + k)
Domain  : Energi & Smart Household
Dataset : Household Energy Consumption (Kaggle)
Kasus   : Pengelompokan dan pengurutan record berdasarkan jam puncak (0-23), k = 24
Kelas   : DS-49-01 (OCH)
Kelompok: Kelompok 8
Anggota :
  1. Nurul Aulia Zainal (103052530012)
  2. Fathiya Alya Ruasnadita (103052500023)
"""

import os
import sys
import time
import random
import pandas as pd
import matplotlib.pyplot as plt

# Menaikkan batas rekursi Python agar aman untuk ukuran masukan n > 1000
sys.setrecursionlimit(20000)

K = 24  # Rentang nilai kunci jam puncak: 0 sampai 23 (k = 24)


# ============================================================================
# 1. ALGORITMA COUNTING SORT ITERATIF - Kompleksitas Waktu: O(n + k)
# ============================================================================
def counting_sort_iterative(data):
    """
    Mengelompokkan dan mengurutkan record konsumsi energi berdasarkan
    jam puncak (0-23) menggunakan Counting Sort versi iteratif (stabil).
    """
    n = len(data)
    count = [0] * K
    output = [None] * n

    # Tahap 1: Menghitung frekuensi kemunculan tiap jam (0..23) -> O(n)
    for record in data:
        count[record['peak_hour']] += 1
    freq = count.copy()

    # Tahap 2: Menghitung prefix sum (frekuensi kumulatif) -> O(k)
    for i in range(1, K):
        count[i] += count[i - 1]

    # Tahap 3: Menyusun array output dari indeks belakang agar STABIL -> O(n)
    for i in range(n - 1, -1, -1):
        hour = data[i]['peak_hour']
        count[hour] -= 1
        output[count[hour]] = data[i]

    return output, freq


# ============================================================================
# 2. ALGORITMA COUNTING SORT REKURSIF - Kompleksitas Waktu: O(n + k)
# ============================================================================
def count_freq_rec(data, count, idx):
    """Tahap 1 rekursif: menghitung frekuensi tiap jam -> T1(n) = T1(n-1) + c1."""
    if idx == len(data):
        return
    count[data[idx]['peak_hour']] += 1
    count_freq_rec(data, count, idx + 1)


def prefix_sum_rec(count, i):
    """Tahap 2 rekursif: menghitung prefix sum -> T2(k) = T2(k-1) + c2."""
    if i == K:
        return
    count[i] += count[i - 1]
    prefix_sum_rec(count, i + 1)


def build_output_rec(data, count, output, idx):
    """Tahap 3 rekursif: menyusun output secara stabil -> T3(n) = T3(n-1) + c3."""
    if idx < 0:
        return
    hour = data[idx]['peak_hour']
    count[hour] -= 1
    output[count[hour]] = data[idx]
    build_output_rec(data, count, output, idx - 1)


def counting_sort_recursive(data):
    """
    Mengelompokkan dan mengurutkan record konsumsi energi berdasarkan
    jam puncak (0-23) menggunakan Counting Sort versi rekursif (stabil).
    """
    n = len(data)
    count = [0] * K
    output = [None] * n

    if n == 0:
        return output, count

    count_freq_rec(data, count, 0)
    freq = count.copy()
    prefix_sum_rec(count, 1)
    build_output_rec(data, count, output, n - 1)

    return output, freq


# ============================================================================
# 3. LOADER DATASET CSV KAGGLE (DENGAN FALLBACK GENERATOR SIMULASI)
# ============================================================================
def _resolve_csv_path(csv_path):
    """Mencari file CSV di folder aktif atau di folder yang sama dengan skrip .py."""
    if os.path.exists(csv_path):
        return csv_path
    if '__file__' in globals():
        local_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), csv_path)
        if os.path.exists(local_path):
            return local_path
    return csv_path


def load_or_generate_data(csv_path, max_rows):
    """
    Membaca dataset Household Energy Consumption (.csv) dan mengekstrak jam puncak (0-23).
    Jika file CSV tidak ditemukan, secara otomatis membuat data simulasi.
    """
    resolved_path = _resolve_csv_path(csv_path)
    try:
        df = pd.read_csv(resolved_path)
        records = []

        # Deteksi kolom jam / timestamp secara otomatis
        hour_col = None
        for col in df.columns:
            if any(key in col.lower() for key in ['hour', 'time', 'date']):
                hour_col = col
                break

        for i in range(min(len(df), max_rows)):
            val = str(df.iloc[i][hour_col]) if hour_col else str(i % 24)
            if ':' in val:
                hour = int(val.split(' ')[-1].split(':')[0]) % 24
            else:
                try:
                    hour = int(float(val)) % 24
                except ValueError:
                    hour = i % 24
            records.append({'id': i + 1, 'peak_hour': hour})

        # Jika baris CSV lebih sedikit daripada max_rows, gandakan secara siklis
        base_len = len(records)
        while len(records) < max_rows and base_len > 0:
            orig = records[len(records) % base_len].copy()
            orig['id'] = len(records) + 1
            records.append(orig)

        return records, f"CSV ({os.path.basename(resolved_path)})"
    except Exception:
        rng = random.Random(42)
        records = [{'id': i + 1, 'peak_hour': rng.randint(0, 23)} for i in range(max_rows)]
        return records, "Simulasi Data Energi (0-23 jam)"


# ============================================================================
# 4. PENGUKURAN RUNNING TIME, TABEL PERBANDINGAN & VISUALISASI GRAFIK
# ============================================================================
def measure_time(data, mode, repeats=5):
    """
    Mengukur rata-rata running time (dalam milidetik) dari beberapa kali pengulangan
    agar hasil pengukuran lebih stabil terhadap fluktuasi sistem operasi.
    """
    total_time = 0.0
    freq = None
    for _ in range(repeats):
        start = time.perf_counter()
        if mode == 'iteratif':
            _, freq = counting_sort_iterative(data)
        else:
            _, freq = counting_sort_recursive(data)
        total_time += (time.perf_counter() - start)
    avg_ms = (total_time / repeats) * 1000.0
    return avg_ms, freq


def run_benchmark(sizes, csv_path):
    """Menjalankan pengujian untuk berbagai ukuran masukan, mencetak tabel, dan membuat grafik."""
    max_n = max(sizes)
    full_data, source = load_or_generate_data(csv_path, max_n)
    print(f"\n[Info] Sumber data: {source} | Total data siap: {len(full_data)} record")

    rows = []
    for n in sizes:
        subset = full_data[:n]
        t_iter, _ = measure_time(subset, 'iteratif')
        t_rec, _ = measure_time(subset, 'rekursif')
        ratio = t_rec / t_iter if t_iter > 0 else 0.0
        rows.append({
            'Input Size (n)': n,
            'Iteratif (ms)': round(t_iter, 4),
            'Rekursif (ms)': round(t_rec, 4),
            'Rasio (Rek/Iter)': f"{ratio:.2f}x"
        })

    df_res = pd.DataFrame(rows)
    print("\n=== TABEL PERBANDINGAN RUNNING TIME (ITERATIF VS REKURSIF) ===")
    print(df_res.to_string(index=False))

    # Visualisasi Grafik Running Time menggunakan Matplotlib
    plt.figure(figsize=(9, 5))
    plt.plot(
        df_res['Input Size (n)'], df_res['Iteratif (ms)'],
        marker='o', linewidth=2.2, color='#1f77b4', label='Counting Sort Iteratif'
    )
    plt.plot(
        df_res['Input Size (n)'], df_res['Rekursif (ms)'],
        marker='s', linewidth=2.2, color='#ff7f0e', label='Counting Sort Rekursif'
    )
    plt.title('Perbandingan Running Time Counting Sort: Iteratif vs Rekursif (k = 24)')
    plt.xlabel('Ukuran Masukan (n record)')
    plt.ylabel('Running Time (milidetik / ms)')
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig('grafik_running_time.png', dpi=150)
    plt.show()

    # Jeda singkat & flush output agar kotak input menu berikutnya tetap tampil rapi di Colab
    sys.stdout.flush()
    time.sleep(1)
    print("\n[Sukses] Grafik tersimpan sebagai 'grafik_running_time.png'.")


# ============================================================================
# 5. ANTARMUKA UTAMA (MENU INTERAKTIF TERMINAL / COLAB)
# ============================================================================
def main():
    csv_path = "household_energy_consumption.csv"

    while True:
        print("\n=================================================================")
        print("   TUBES MK AKA - COUNTING SORT (HOUSEHOLD ENERGY CONSUMPTION)   ")
        print("   Kelompok 8 (DS-49-01): Nurul Aulia Zainal & Fathiya Alya R.   ")
        print("=================================================================")
        print("1. Jalankan Counting Sort ITERATIF (Input Size Custom)")
        print("2. Jalankan Counting Sort REKURSIF (Input Size Custom)")
        print("3. Bandingkan Iteratif vs Rekursif (1 Input Size Custom)")
        print("4. Benchmark Lengkap (Banyak Ukuran Input + Tabel + Grafik)")
        print("5. Keluar")
        sys.stdout.flush()

        choice = input("Pilih menu (1-5): ").strip()

        if choice in ['1', '2']:
            try:
                n = int(input("Masukkan ukuran input (n), disarankan <= 3000 untuk rekursif: "))
                if n <= 0:
                    raise ValueError
            except ValueError:
                print("[Error] Masukkan bilangan bulat positif.")
                continue

            data, src = load_or_generate_data(csv_path, n)
            mode = 'iteratif' if choice == '1' else 'rekursif'
            t_ms, freq = measure_time(data, mode)
            print(f"\n[Hasil] Mode: {mode.upper()} | Sumber: {src} | n = {n}")
            print(f"Running Time: {t_ms:.4f} ms")
            print("\nRingkasan Pengelompokan Jam Puncak (0-23):")
            for h in range(K):
                print(f"  Jam {h:02d}:00 -> {freq[h]} record")

        elif choice == '3':
            try:
                n = int(input("Masukkan ukuran input (n), misal 1000: "))
                if n <= 0:
                    raise ValueError
            except ValueError:
                print("[Error] Masukkan bilangan bulat positif.")
                continue
            run_benchmark([n], csv_path)

        elif choice == '4':
            raw = input(
                "Masukkan daftar ukuran input dipisah koma "
                "(kosongkan untuk default 10,100,250,500,1000,2000,3000): "
            ).strip()
            if raw:
                sizes = [int(x.strip()) for x in raw.split(',') if x.strip().isdigit() and int(x.strip()) > 0]
                if not sizes:
                    sizes = [10, 100, 250, 500, 1000, 2000, 3000]
            else:
                sizes = [10, 100, 250, 500, 1000, 2000, 3000]
            run_benchmark(sizes, csv_path)

        elif choice == '5':
            print("Program selesai. Terima kasih!")
            break
        else:
            print("[Error] Pilihan tidak valid, silakan pilih 1-5.")


if __name__ == "__main__":
    main()
