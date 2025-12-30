from dataclasses import dataclass
from itertools import product

@dataclass
class Item:
    code: int
    name: str
    w: int
    v: int

items = [
    Item(1,  "Beras 5 kg",                    5, 30),
    Item(2,  "Air mineral 6 botol (1.5L)",    9, 40),
    Item(3,  "Mie instan 10 pcs",             2, 18),
    Item(4,  "Sarden kaleng 6 pcs",           3, 22),
    Item(5,  "Selimut",                       2, 20),
    Item(6,  "P3K (obat + perban)",           1, 28),
    Item(7,  "Susu bayi",                     2, 26),
    Item(8,  "Masker medis 1 box",            1, 12),
    Item(9,  "Pampers bayi 1 pack",           3, 24),
    Item(10, "Vitamin 1 botol",               1, 14),
]

W = 15
n = len(items)

print("=== DATA ITEM (10) ===")
print(f"{'i':<3}{'Kode':<6}{'Item':<32}{'w':>4}{'v':>4}")
print("-"*55)
for i,it in enumerate(items, start=1):
    print(f"{i:<3}{it.code:<6}{it.name:<32}{it.w:>4}{it.v:>4}")
print("-"*55)
print("Kapasitas W =", W, "kg")

dp = [[0]*(W+1) for _ in range(n+1)]

print("\n=== STEP 2: Inisialisasi dp[0][w] = 0 dan dp[i][0] = 0 ===")
print("Baris dp[0] (tanpa item):", dp[0])
print("\n=== STEP 3: Proses Pengisian Tabel DP (per item) ===")

for i in range(1, n+1):
    it = items[i-1]
    for w in range(0, W+1):

        not_take = dp[i-1][w]
        if it.w <= w:
            take = dp[i-1][w - it.w] + it.v
        else:
            take = -10**9 

        dp[i][w] = max(not_take, take)
    print(f"\nSetelah memproses item {i}: [{it.code}] {it.name} (w={it.w}, v={it.v})")
    print("w  :", " ".join([f"{k:>3}" for k in range(W+1)]))
    print("dp :", " ".join([f"{dp[i][k]:>3}" for k in range(W+1)]))
print("\n=== STEP 4: Contoh Perhitungan (Transisi) ===")

i = 2
w = 15
it = items[i-1]  
not_take = dp[i-1][w]
take = dp[i-1][w-it.w] + it.v  
print(f"Contoh i={i} (item: {it.name}), kapasitas w={w}")
print("Tidak ambil:", f"dp[{i-1}][{w}] = {not_take}")
print("Ambil     :", f"dp[{i-1}][{w-it.w}] + {it.v} = dp[{i-1}][{w-it.w}] + {it.v} = {dp[i-1][w-it.w]} + {it.v} = {take}")
print("dp[i][w]  :", f"max({not_take}, {take}) = {dp[i][w]}")

max_value = dp[n][W]
print("\n=== STEP 5: Nilai Optimal ===")
print("Nilai maksimum dp[n][W] =", f"dp[{n}][{W}] =", max_value)
print("\n=== STEP 6: Backtracking (Rekonstruksi Item Terpilih) ===")
selected = []
w = W
for i in range(n, 0, -1):
    if dp[i][w] != dp[i-1][w]:
        it = items[i-1]
        selected.append(it)
        print(f"Ambil item {it.code} karena dp[{i}][{w}] != dp[{i-1}][{w}]  -> pilih [{it.code}] {it.name}")
        w -= it.w
    else:
        it = items[i-1]
        print(f"Tidak ambil item {it.code} karena dp[{i}][{w}] == dp[{i-1}][{w}]")

selected.reverse()
total_w = sum(it.w for it in selected)
total_v = sum(it.v for it in selected)

print("\n\n================= OUTPUT WAJIB (SCREENSHOT) =================")
print("Nilai maksimum      :", total_v)
print("Total berat         :", total_w, "kg")
print("\nDaftar item terpilih:")
print(f"{'Kode':<5}{'Item':<32}{'w':>4}{'v':>4}")
print("-"*55)
for it in selected:
    print(f"{it.code:<5}{it.name:<32}{it.w:>4}{it.v:>4}")
print("-"*55)
print("=============================================================")
print("\n=== STEP 8 (Opsional): Validasi Brute Force (2^10 = 1024) ===")

best_bf_val = -1
best_bf_w = None
best_bf_pick = None

for mask in product([0,1], repeat=n):
    w_sum = 0
    v_sum = 0
    picks = []
    for i, take in enumerate(mask):
        if take:
            w_sum += items[i].w
            v_sum += items[i].v
            picks.append(items[i].code)
    if w_sum <= W and v_sum > best_bf_val:
        best_bf_val = v_sum
        best_bf_w = w_sum
        best_bf_pick = picks

print("Brute force nilai terbaik :", best_bf_val)
print("Brute force total berat    :", best_bf_w)
print("Brute force item terpilih  :", best_bf_pick)

print("\nCek DP == Brute Force ? ", (best_bf_val == total_v))