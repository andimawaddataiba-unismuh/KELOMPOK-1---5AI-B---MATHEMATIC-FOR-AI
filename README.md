📌 Deskripsi Proyek

Proyek ini merupakan implementasi algoritma 0/1 Knapsack menggunakan Dynamic Programming (DP) untuk menentukan kombinasi paket bantuan bencana yang memberikan nilai manfaat maksimum tanpa melebihi kapasitas angkut kendaraan. Setiap paket bantuan hanya dapat dipilih satu kali atau tidak dipilih sama sekali, sehingga permasalahan ini dimodelkan sebagai 0/1 Knapsack Problem.
🎯 Tujuan
Tujuan dari implementasi ini adalah:
1. Menentukan nilai manfaat maksimum dari kombinasi paket bantuan.
2. Menentukan daftar item bantuan yang terpilih.
3. Memastikan total berat tidak melebihi kapasitas knapsack.
4. Menunjukkan proses penyelesaian menggunakan Dynamic Programming.

📥 Data Masukan
Jumlah item: 10 paket bantuan bencana
Kapasitas knapsack: 15 kg
Setiap item memiliki:
Bobot (kg)
Nilai manfaat

⚙️ Metode yang Digunakan
Metode yang digunakan adalah Dynamic Programming (DP) dengan pendekatan bottom-up.
Solusi dibangun menggunakan tabel dua dimensi dp[i][w],dimana:
i menunjukkan jumlah item yang dipertimbangkan
w menunjukkan kapasitas berat
Nilai optimal diperoleh pada sel dp[n][w]

Program menghasilkan:
Nilai maksimum yang dapat diperoleh.
Daftar item terpilih beserta bobot dan nilainya.
Total berat item terpilih.
