from typing import List, Tuple

def knapsack_dp(items: List[Tuple[int, str, int, int]], M: int, show_process: bool = True):
    """
    items: list of tuple (no_item, operator, weight, value)
    M: kapasitas knapsack
    show_process: True untuk menampilkan proses (log)
    """

    n = len(items)
    weights = [it[2] for it in items]
    values  = [it[3] for it in items]
    dp = [[0]*(M+1) for _ in range(n+1)]

    if show_process:
        print("=== PROSES PENGISIAN DP TABLE (ringkas) ===")
        print(f"Jumlah item (n) = {n}")
        print(f"Kapasitas (M)   = {M}\n")

    for i in range(1, n+1):
        wi = weights[i-1]
        vi = values[i-1]

        if show_process:
            no_item, op, _, _ = items[i-1]
            print(f"[Item {no_item}] {op:9s} | weight={wi:>3} | value={vi:>2}")

        for w in range(M+1):
            if wi <= w:
                take = vi + dp[i-1][w-wi]
                skip = dp[i-1][w]
                dp[i][w] = max(skip, take)
            else:
                dp[i][w] = dp[i-1][w]
        if show_process:
            print(f"  -> Optimal sementara pada kapasitas {M}: {dp[i][M]}\n")
    max_value = dp[n][M]
    w = M
    picked_indices = []

    if show_process:
        print("=== BACKTRACKING (ambil item terpilih) ===")

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            picked_indices.append(i)  # i adalah index item (1-based)
            if show_process:
                no_item, op, wi, vi = items[i-1]
                print(f"Ambil Item {no_item} ({op}) -> w: {w} - {wi} = {w-wi}")
            w -= weights[i-1]
        else:
            if show_process:
                no_item, op, wi, vi = items[i-1]
                print(f"Tidak ambil Item {no_item} ({op})")

    picked_indices.reverse()

    total_weight = sum(weights[i-1] for i in picked_indices)
    print("\n=== HASIL AKHIR (sesuai permintaan tugas) ===")
    print("Nilai maksimum (Total transaksi) :", max_value)
    print("Daftar item terpilih (No item)   :", picked_indices)
    print("Total berat (Total nominal)      :", total_weight)

    print("\nRincian item terpilih:")
    for idx in picked_indices:
        no_item, op, wt, val = items[idx-1]
        print(f"- Item {no_item:>2} | {op:<9} | Nominal={wt:>3} | Transaksi={val:>2}")
    return max_value, picked_indices, total_weight, dp


if __name__ == "__main__":
    items = [
        (1,  "Telkomsel", 10, 15),
        (2,  "XL",        25,  9),
        (3,  "Indosat",   20, 12),
        (4,  "Tri",       10, 18),
        (5,  "Telkomsel", 50,  6),
        (6,  "XL",        10, 11),
        (7,  "Indosat",   25,  8),
        (8,  "Tri",       20, 14),
        (9,  "Telkomsel", 20, 10),
        (10, "XL",        50,  5),
    ]

    M = 100
    knapsack_dp(items, M, show_process=True)