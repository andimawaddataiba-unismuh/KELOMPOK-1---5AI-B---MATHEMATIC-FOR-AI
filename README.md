Implementasi algoritma 0/1 Knapsack pada studi kasus transaksi pulsa dilakukan menggunakan pendekatan Dynamic Programming (DP). Setiap transaksi direpresentasikan sebagai sebuah item dengan bobot (weight) berupa nominal pulsa (dalam ribuan rupiah) dan nilai (value) berupa jumlah transaksi. Kapasitas knapsack ditetapkan sebesar M = 100, yang merepresentasikan batas modal maksimum.

Proses implementasi diawali dengan inisialisasi tabel DP berukuran 
(
𝑛
+
1
)
×
(
𝑀
+
1
)
(n+1)×(M+1), di mana 
𝑛
n adalah jumlah item. Elemen 
𝑑
𝑝
[
𝑖
]
[
𝑤
]
dp[i][w] menyatakan nilai maksimum yang dapat diperoleh dengan mempertimbangkan i item pertama pada kapasitas w. Tabel ini diisi secara iteratif dengan membandingkan dua kemungkinan pada setiap item, yaitu tidak mengambil item atau mengambil item jika bobotnya tidak melebihi kapasitas yang tersedia. Nilai maksimum dari kedua kemungkinan tersebut disimpan pada tabel DP.

Setelah tabel DP terisi penuh, nilai optimal diperoleh pada sel 
𝑑
𝑝
[
𝑛
]
[
𝑀
]
dp[n][M]. Untuk mengetahui item mana saja yang terpilih, dilakukan proses backtracking dari sel tersebut dengan menelusuri perbedaan nilai antara 
𝑑
𝑝
[
𝑖
]
[
𝑤
]
dp[i][w] dan 
𝑑
𝑝
[
𝑖
−
1
]
[
𝑤
]
dp[i−1][w]. Jika terdapat perbedaan, maka item ke-i dinyatakan terpilih dan kapasitas dikurangi sebesar bobot item tersebut. Proses ini dilanjutkan hingga seluruh item dievaluasi.

Berdasarkan hasil implementasi, diperoleh nilai maksimum total transaksi sebesar 80 dengan total nominal 90, yang tidak melampaui kapasitas knapsack. Item terpilih adalah item 1, 3, 4, 6, 8, dan 9. Hasil ini menunjukkan bahwa algoritma Dynamic Programming mampu menentukan kombinasi transaksi pulsa yang paling optimal secara efisien dibandingkan pendekatan brute force, terutama ketika jumlah item semakin besar.
