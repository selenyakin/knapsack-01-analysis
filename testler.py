"""0/1 Sırt Çantası algoritmaları için otomatik doğrulama testleri."""

import random

from knapsack import (
    Item,
    backtracking,
    brute_force,
    dp_memoization,
    dp_tabulation,
    generate_items,
    greedy,
)


def tablo_yazdir(baslik, sutunlar, satirlar):
    genislikler = [len(s) for s in sutunlar]
    for satir in satirlar:
        for i, hucre in enumerate(satir):
            genislikler[i] = max(genislikler[i], len(str(hucre)))

    ayirici = "+" + "+".join("-" * (g + 2) for g in genislikler) + "+"
    print(f"\n{baslik}")
    print(ayirici)
    print("| " + " | ".join(f"{sutunlar[i]:<{genislikler[i]}}" for i in range(len(sutunlar))) + " |")
    print(ayirici)
    for satir in satirlar:
        print("| " + " | ".join(f"{str(satir[i]):<{genislikler[i]}}" for i in range(len(satir))) + " |")
    print(ayirici)


def check_solution(items, capacity, max_value, selected_ids):
    item_map = {item.item_id: item for item in items}
    total_w = sum(item_map[i].weight for i in selected_ids)
    total_v = sum(item_map[i].value for i in selected_ids)
    assert len(selected_ids) == len(set(selected_ids)), "Aynı nesne iki kez seçilmiş!"
    assert total_w <= capacity, f"Kapasite aşıldı: {total_w} > {capacity}"
    assert total_v == max_value, f"Değer uyuşmuyor: {total_v} != {max_value}"


def test_greedy_counterexample():
    """Açgözlü seçimin en iyi sonucu bulamadığı karşı örneği (W = 50) doğrular."""
    items = [
        Item(0, weight=10, value=60, name="A"),
        Item(1, weight=20, value=100, name="B"),
        Item(2, weight=30, value=120, name="C"),
    ]
    capacity = 50

    bf_val, bf_ids = brute_force(items, capacity)
    grd_val, grd_ids = greedy(items, capacity)
    bt_val, bt_ids = backtracking(items, capacity)
    memo_val, memo_ids = dp_memoization(items, capacity)
    tab_val, tab_ids = dp_tabulation(items, capacity)

    assert bf_val == bt_val == memo_val == tab_val == 220
    assert grd_val == 160

    satirlar = [
        ["Kaba Kuvvet", bf_val, str(bf_ids), "Optimal"],
        ["Budamalı Geri İzleme", bt_val, str(bt_ids), "Optimal"],
        ["DP (Memoization)", memo_val, str(memo_ids), "Optimal"],
        ["DP (Tabulation)", tab_val, str(tab_ids), "Optimal"],
        ["Açgözlü (Greedy)", grd_val, str(grd_ids), "Optimum değil (-60)"],
    ]
    tablo_yazdir(
        "AÇGÖZLÜ KARŞI ÖRNEK TESTİ (W = 50)",
        ["Yaklaşım", "Toplam Değer", "Seçilenler", "Durum"],
        satirlar,
    )


def test_100_random_examples():
    """n <= 20 olan 100 rastgele örnekte geri izleme ve DP'yi kaba kuvvetle karşılaştırır."""
    rng = random.Random(42)

    for test_no in range(1, 101):
        input_type = "uncorrelated" if test_no <= 50 else "strongly_correlated"
        n = rng.randint(18, 20) if test_no % 10 == 0 else rng.randint(1, 16)

        items = generate_items(n, input_type=input_type, seed=1000 + test_no)
        total_weight = sum(item.weight for item in items)
        capacity = rng.randint(1, total_weight)

        bf_val, bf_ids = brute_force(items, capacity)
        bt_val, bt_ids = backtracking(items, capacity)
        memo_val, memo_ids = dp_memoization(items, capacity)
        tab_val, tab_ids = dp_tabulation(items, capacity)
        grd_val, grd_ids = greedy(items, capacity)

        for val, ids in (
            (bf_val, bf_ids),
            (bt_val, bt_ids),
            (memo_val, memo_ids),
            (tab_val, tab_ids),
            (grd_val, grd_ids),
        ):
            check_solution(items, capacity, val, ids)

        assert bt_val == bf_val, f"Test {test_no}: Backtracking hatalı ({bt_val} != {bf_val})"
        assert memo_val == bf_val, f"Test {test_no}: DP Memoization hatalı ({memo_val} != {bf_val})"
        assert tab_val == bf_val, f"Test {test_no}: DP Tabulation hatalı ({tab_val} != {bf_val})"
        assert grd_val <= bf_val, f"Test {test_no}: Açgözlü optimalden büyük olamaz!"

    ozet = [
        ["İlişkisiz (n <= 20)", "50", "50 / 50", "BASARILI"],
        ["Güçlü İlişkili (n <= 20)", "50", "50 / 50", "BASARILI"],
        ["TOPLAM", "100", "100 / 100", "TUM TESTLER GECTI"],
    ]
    tablo_yazdir(
        "OTOMATİK DOĞRULAMA TEST SONUÇLARI (Geri İzleme & DP vs. Kaba Kuvvet)",
        ["Veri Türü", "Örnek Sayısı", "Eşleşme", "Sonuç"],
        ozet,
    )


if __name__ == "__main__":
    test_greedy_counterexample()
    test_100_random_examples()
